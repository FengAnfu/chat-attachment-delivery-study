"""Verify this release offline with Python 3 (no third-party dependencies)."""
import hashlib
import hmac
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FILES = {
    "LICENSE", "README.md", "README.en.md", "verify.py", "evidence/paired-view.png",
    "evidence/frame-bindings.json", "evidence/file-comparison.json",
    "evidence/tcp-ack.json", "evidence/icon-count.json",
}

class VerificationError(ValueError):
    """An expected integrity failure with an explanation in both languages."""


def require(ok, message):
    if not ok:
        raise VerificationError(message)

def record(name):
    return json.loads((ROOT / "evidence" / (name + ".json")).read_text(encoding="utf-8"))

def is_tag(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None

def main():
    hashes = {}
    lines = (ROOT / "SHA256SUMS").read_text(encoding="ascii").splitlines()
    for line in lines:
        digest, name = line.split("  ", 1)
        require(is_tag(digest) and name in FILES and name not in hashes, "清单条目不合法 / Invalid manifest entry")
        target = ROOT / name
        require(not target.is_symlink() and target.is_file(), "正式文件缺失或为符号链接 / Missing release file or symbolic link: " + name)
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        require(hmac.compare_digest(digest, actual), "文件摘要不符 / File digest mismatch: " + name)
        hashes[name] = actual
    require(set(hashes) == FILES, "校验清单不完整 / Incomplete manifest")
    frames = record("frame-bindings")
    tags = frames["source_frame_tags"]
    require(set(tags) == {"sender", "receiver"} and all(is_tag(v) for v in tags.values())
            and tags["sender"] != tags["receiver"], "原始帧标签无效 / Invalid source-frame tags")
    require(frames["figure_sha256"] == hashes["evidence/paired-view.png"], "图像与记录不一致 / Figure digest differs from the frame record")
    files = record("file-comparison")
    require(files["algorithm"] == "HMAC-SHA256" and is_tag(files["control_source_tag"]) and
            hmac.compare_digest(files["control_source_tag"], files["control_return_tag"]), "对照标签不一致 / Control-file tags do not match")
    require(files["checks"] == {"control_and_return_byte_for_byte_equal": True,
                                "control_and_return_hmac_equal": True,
                                "test_and_control_equal_length": True,
                                "test_and_control_identical_content": False}, "文件比对记录不一致 / Inconsistent file-comparison record")
    tcp = record("tcp-ack")
    before, data, after = tcp["trace"]
    require(before["direction"] == after["direction"] == "inbound" and
            data["direction"] == "outbound", "TCP 方向关系不符 / Unexpected TCP packet directions")
    require(before["tcp_flags_hex"] == after["tcp_flags_hex"] == "0x10" and
            data["tcp_flags_hex"] == "0x18", "TCP 标志位不符 / Unexpected TCP flags")
    require(before["ack"] == data["seq"] and after["ack"] == data["payload_end_exclusive"]
            and before["ack"] != after["ack"], "TCP 累计确认关系不符 / Inconsistent TCP cumulative acknowledgments")
    require(is_tag(tcp["private_transcript_hmac_sha256"]) and len(tcp["checks"]) == 7 and
            all(v is True for v in tcp["checks"].values()), "TCP 核验记录不完整 / Incomplete TCP verification record")
    counts = record("icon-count")
    require(counts["visible_pdf_icons"] == {"sender": 4, "receiver": 2}, "图标计数与报告不符 / Icon counts differ from the report")
    print(f"通过。已核验 {len(hashes)} 个公开文件、图像对应关系、卡片计数、对照标签和 TCP 序号关系。")
    print("Passed: release files, figure binding, icon counts, control-file tags and TCP sequence relationships.")
    print("本次校验仅涵盖公开材料。This check covers the public release only.")

if __name__ == "__main__":
    try:
        main()
    except VerificationError as exc:
        sys.exit("核验失败 / Verification failed: " + str(exc))
    except OSError:
        sys.exit("核验失败：无法读取校验清单或公开文件。 / Verification failed: could not read the manifest or a release file.")
    except (KeyError, TypeError, ValueError, AttributeError, IndexError):
        sys.exit("核验失败：清单或核对记录格式无效。 / Verification failed: invalid manifest or evidence-record format.")
