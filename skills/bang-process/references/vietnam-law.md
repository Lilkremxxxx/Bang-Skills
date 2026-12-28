# Vietnamese law that shapes the design

Not legal advice. Checked 28 Dec 2026 from copies of the texts on unofficial sites and from law-firm summaries. Tell the user to check the official text or ask a lawyer before relying on it, and say this every time you use this file.

## Personal data: Law 91/2025/QH15 and Decree 356/2025, in force since 1 Jan 2026

- **Consent** is never pre-ticked, is separate per purpose, and leaves a record. Some cases do not need it, such as performing a contract.
- **Relief for small players** covers only the impact assessment of processing (Art. 21), its updates (Art. 22) and appointing data-protection staff (Art. 33.2). Small enterprises and startups may choose not to do these for five years; household businesses and micro-enterprises are exempt. The relief ends when selling data-processing services, directly processing sensitive data, or reaching 100,000 people in total ([law](https://ketoananpha.vn/luat-bao-ve-du-lieu-ca-nhan-nam-2025), Art. 38; [decree](https://hethongphapluat.com/nghi-dinh-356-2025-nd-cp-huong-dan-luat-bao-ve-du-lieu-ca-nhan.html), Art. 41).
- **Sending data abroad is outside that relief** (Art. 20). Using a platform outside Vietnam to process personal data collected in Vietnam counts. Organisations **and individuals** file a transfer impact assessment within 60 days of the first transfer. The exceptions in Decree 356 Art. 17 are narrow and none names AI APIs or general cloud use. So a foreign AI API or foreign cloud probably counts (inference). Cheapest answer: do not send personal data, or mask it first.
- **Individuals.** The relief names enterprises and household businesses, and the decree has a transfer form for individuals. Never tell a student or solo builder they are exempt.
- **Breach:** 72 hours from discovery to notify the authority when harm is possible to security, public order, or a person's life, health, honour, dignity or property (Art. 23). Not every incident qualifies.

Identity numbers, health and similar data: ask first whether the product needs them at all.

## AI: Law 134/2025/QH15, in force since 1 Mar 2026

- Whoever puts an AI system into use under their own name is its provider, even when the model belongs to someone else. Applies to individuals ([English reference text](https://en.baochinhphu.vn/viet-nams-law-on-artificial-intelligence-111260715113551787.htm)).
- Classify the system as high, medium or low risk **before** use. High and medium need a file and a notification to the Ministry of Science and Technology.
- Users must know they are dealing with AI. Whether a notice alone makes a public chatbot low-risk is not settled, so treat it as possibly medium ([Decree 142/2026](https://hethongphapluat.com/nghi-dinh-142-2026-nd-cp-huong-dan-luat-tri-tue-nhan-tao.html)).
- Education: one law firm reports that Decision 33/2026 lists three education systems as high-risk. Not confirmed from a second source. Find the original text before designing.

## Default list for a small product

Written purpose per field; notice and unticked consent with a log; deletion path; nothing personal sent to a foreign AI API, or the transfer file prepared; AI notice; written risk class with reasons; who to notify, kept in the runbook.
