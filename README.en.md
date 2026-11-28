# Private-chat attachment delivery on an unnamed messaging platform in everyday use in China

[中文](README.md)

**In the round pictured below, the recipient received two other PDFs that the sender had sent separately as controls.** The chat took place on an unnamed messaging platform in everyday use in China. Both PDFs under test appeared as attachment cards in the sender’s chat. Neither appeared as a card in the recipient’s chat. Each control had the same byte length as its paired test file, and both files exported by the recipient matched their respective control originals byte for byte. The records support delivery of the separately sent controls and provide no evidence of file substitution. The cause of the delivery difference, including whether content moderation played a part, remains undetermined.

## What appeared on each screen

![Two views of the same private chat. Four PDF icons are visible on the sender’s screen and two on the recipient’s.](evidence/paired-view.png)

**Figure 1. One round with the size-matched controls.** The sender saw four PDF cards. The recipient saw two, one for each size-matched control. The general control arrived and was opened in a separate round. Each column comes from one sampled frame with both the start and end messages on screen. The same computer recorded the frames less than a second apart. The retained image fragments were converted to grayscale. The visible parts of the cards and their PDF icons keep their positions within each frame, and the original words for “start” and “end” remain visible. Opaque masks cover account details, other chat text, filenames, sizes, times, and the background. The column headings and caption were added for publication.

As a check on the figure, a program counted icons **before masking**, across the full width of the original chat area between the two messages. It matched connected red regions to a confirmed PDF icon using the icon’s proportions, outline, and lettering. It found four on the sender’s screen and two on the recipient’s. This method counts visible icons of that design. Identifying the files required the original filenames and document previews in the private records. [Icon count](evidence/icon-count.json)

Across the observed rounds, the recipient received ordinary text messages and three distinct PDFs. The recipient opened all three and viewed the contents of the two size-matched controls shown here and the general control sent in a separate round.

| Item | Sender’s screen | Recipient’s screen | Separate check |
| --- | --- | --- | --- |
| Two test PDFs | Both had cards in the chat. | Neither file appeared as a card in any verified recipient chat window. | Every page of both source PDFs rendered locally. |
| One general control PDF | A card appeared. | The card arrived, and the recipient opened the document. | The download screen and document contents were verified. No recipient-exported copy was available for hashing or byte comparison. |
| Two size-matched control PDFs | Both had cards in the chat. | Both cards arrived, and the recipient opened both documents. | Each control had the same byte length as its paired test file. Both recipient-exported controls matched their respective sources byte for byte. |
| Ordinary text, including the start and end messages | Visible. | Received and visible. | The start and end messages identify the same round on the two screens. |

A separate round with the test files and controls sent in alternating order showed the same pattern. Repeated sends may reuse cached data, so the number of send actions does not establish the number of independent uploads. The records cover the observed chat windows. Delivery the following day was not checked.

## Did the recipient get an intact file?

The public release includes one worked comparison. The control and its paired test file had equal byte lengths and different contents. A byte-for-byte comparison found that the control exported by the recipient was identical to its source. A second check computed an HMAC-SHA256 tag for each copy with the same private, randomly generated key. Readers can compare the two published tags. Repeating the calculation requires both files and the key. This lets readers see the agreement without publishing a searchable fingerprint of the source file. [File comparison](evidence/file-comparison.json)

## What the network acknowledgment establishes

Three packets from the same TCP connection on the sending device were checked against the original capture. The letters A and B stand in for sequence numbers. The public record omits addresses, ports, times, and payload length. [Three-packet record](evidence/tcp-ack.json)

| Order | Direction | TCP flags | Observation |
| --- | --- | --- | --- |
| 1 | Network peer → sender | ACK | The peer expected the next byte at A. |
| 2 | Sender → network peer | PSH, ACK | The sender transmitted data starting at A and ending just before B. |
| 3 | Network peer → sender | ACK | The cumulative acknowledgment advanced to B and covered those bytes. |

The peer acknowledged data from the sending device at the transport layer. The capture does not identify a particular PDF in those bytes or establish that its upload finished, the application accepted it, or the recipient received it. Delivery of the controls shows that PDFs of the same total sizes could arrive under the conditions observed. Differences in document structure, client state, caching, or server-side handling remain possible. The study had no access to the platform’s internal acceptance, moderation, or delivery logs.

## Could an account have been flagged?

Every round used the same pair of accounts. If a risk-control system flagged an account, a contact relationship or the conversation, attachment handling might differ. This is an untested hypothesis. The study did not compare other accounts or obtain account-status records, moderation decisions or delivery logs. It therefore cannot establish that a flag existed, which side it might have affected, or whether it influenced these files. File-processing faults and cache differences also remain possible.

## Offline verification / 离线核验

From the extracted release directory, run the following command. It uses the Python 3 standard library and works offline. 在解压目录运行同一条命令即可离线核验。

```sh
python3 verify.py
```

The script checks the SHA-256 digests of the released files against the manifest. It also checks that the figure’s digest matches the frame record, the reported icon counts agree, the control tags match, and the symbolic TCP sequence and acknowledgment numbers fit the three-packet account. These checks can be repeated using the public files alone. [Frame and figure record](evidence/frame-bindings.json) · [Release manifest](SHA256SUMS)

Recounting icons before masking requires the original frames. Reproducing the figure also requires the retained masking rules. A reviewer with the original records and private key can recompute the tags for the source frames, the file comparison, and the packet transcript, and check the packet fields against the capture. The public manifest can show whether a copy matches this release. It carries no third-party signature or trusted timestamp, and the original capture’s provenance cannot be authenticated from the manifest alone.

## License and disclaimer

The contributors’ original code, report and captions are available under the [MIT License](LICENSE). Third parties may hold rights in elements of the screen excerpts. The contributors grant rights only to material they are entitled to license.

The findings describe the tested account pair, files and observation windows. They cannot establish the platform’s internal rules, an account’s risk status, or the experience of other users. The materials are provided as is for research and review. When quoting the results, please retain the scope, captions and limitations. The warranty and liability provisions are set out in the MIT License.
