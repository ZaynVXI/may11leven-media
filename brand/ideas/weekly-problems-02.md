---
name: weekly-problems-02
description: Weekly worldwide problem research, run 02 (public summary). Asia-Pacific and Latin America, plus one Africa link. Personal-data duties with a May 2027 deadline in India and live fines in Kenya, and Pix payment fraud at Brazilian online checkouts. Specific builds, limits, proof tests and scores. Read before choosing the next product idea. Builds are held back in the Project.
---

# Weekly problem research, run 02

The brief: every week, research real problems worldwide and find how our services can solve them with real solutions, not generic ones. This run covered Asia-Pacific and Latin America, with one link back to Africa. Everything here is research. Nothing has been tested with a real person, and no claim below is about a result we produced.

This is the public summary. The builds, flows and agent lanes are held back in the Project, because this repo is public.

How to read the scores: same six criteria as the earlier scans (reach, evidence, our edge, services, working tool, fresh), 1 to 5 each, out of 30. They are judgement, not customer evidence.

Source labels: [official] a government or regulator page, [news] reporting, [law blog] a law or consulting firm blog, [vendor] a company that sells a product in the space. Most figures below are second-hand and are marked.

## What earlier work already covers (so this run does not repeat it)
Nod (photo consent for venues), Ally, Receipt, Encore, Direct, Found, Proof, Scout, Brief, Fair, Official (impersonation of small businesses in Africa), Lot (EUDR), and the idea vault: Quote, Deposit, Fees, Stock, Earnings, Preflight. Problem 1 below is close to Nod in kind and Problem 2 is close to Official in kind. Both overlaps are stated in the entries and counted in the "fresh" score.

## Problem 1: Small businesses must run a proper personal-data notice and request process (India deadline, Kenya fines)

**The rules and the money.**
- India: the Digital Personal Data Protection Rules were notified on 14 November 2025 and give an 18-month phased period ([PIB backgrounder](https://pib.gov.in/PressReleasePage.aspx?PRID=2190655), [official]). A law firm blog gives the date for ordinary businesses as 13 May 2027, and notes that as of 9 December 2026 no amendment to the start rule had been gazetted ([Emerge Legal](https://emergelegal.in/dpdp-rules-2025-compliance-deadline-may-2027/), [law blog]). PIB itself gives no calendar date for that part, so the exact day needs checking against the Gazette.
- What it asks of every business that handles customers' digital personal data, per PIB: a separate consent notice that is clear and easy to understand and states the purpose; plain-language breach notices; published contact details for data questions; and answers to access, correction and erasure requests within ninety days ([PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2190655)). The law blog adds a working link to withdraw consent, a complaint route, and parental consent for anyone under 18 ([Emerge Legal](https://emergelegal.in/dpdp-rules-2025-compliance-deadline-may-2027/)).
- Top penalty: up to ₹250 crore for failing to keep reasonable security safeguards, up to ₹200 crore for failing to report a breach, up to ₹50 crore for other breaches ([PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2190655)). These are maximums set by the Act. They say nothing about what a small shop would actually pay.
- Kenya: this is already enforced. The data regulator told entities handling personal data to register or face a fine of up to Ksh5 million, in a notice reported on 4 June 2026 ([Kenyans.co.ke](https://www.kenyans.co.ke/news/123982-odpc-directs-entities-handling-peoples-data-register-or-face-ksh5-million-fine)). On 28 August 2026 it gave businesses with expired certificates 14 days, to 11 September (now past), to renew or face enforcement. Renewal costs Ksh2,000 for micro and small entities, certificates last 24 months, and the regulator has published the names of organisations with expired certificates ([Kenyans.co.ke](https://www.kenyans.co.ke/news/126600-odpc-gives-businesses-14-days-renew-expired-certificates-or-face-penalties)).
- Real fines on small operators, from a law firm's summary of 2023 complaints, published 31 December 2025: a school paid Ksh4.5 million for posting pupils' images and videos without parental consent, and a lounge was fined Ksh1.8 million for failing to follow an enforcement notice after posting a customer's photo, with a privacy notice that was not visible at the entrance ([Mutie Advocates](https://mutie-advocates.com/recent-odpc-decisions-on-the-use-of-personal-photos-videos-in-kenya/), [law blog]; the page gives no decision dates).

**Who hurts.** Small businesses that collect names, phone numbers, photos or health and school details through paper forms, WhatsApp, Google Forms and website forms: clinics, salons, gyms, schools, tutoring centres, restaurants, shops with loyalty lists. They have a duty, no legal team, and no plain template.

**Why now.** India is about four and a half months from the date the law blog gives. Kenya's regulator is publishing names and chasing renewals this year.

**What is broken in the current options.** Law firm and vendor material explains the law at length and sells audits (Emerge Legal and similar pages above). We found no small-business tool that produces the customer-facing pieces themselves: a notice people actually read, a consent screen, a request page, and a log that shows requests were answered on time. We have not checked this with anyone, and consent-management vendors may cover it for larger firms.

**Direction (one line).** A customer-facing notice, consent screen and request page for small businesses, with a simple log that shows requests were answered on time. The full flows are held back in the Project.

**Limits.** Give legal advice, say a business is compliant, file registrations or reports for anyone, decide whether a breach is reportable, or hold the personal data ourselves in the concept. We will not claim the penalty figures apply to a small shop.

**Services:** 01 brand (the notice look and the counter QR), 02 web (notice and request pages), 03 app (the log), 05 automation (clocks, reminders, renewal dates), 06 agent (the lane above), 07 content. Six of seven.

**Cheapest proof test.** Build the notice, consent screen and request page as a concept for an invented clinic and an invented gym, both labelled concept. Show it to five small business owners (two in India, two in Kenya, one anywhere) and ask: have you seen the rule, who handles customer data requests today, what would stop you putting this on your counter. We never contact them ourselves; the founder decides outreach.

**Honest risk.** Consent-management and privacy-policy generators already exist for larger sites. Owners may not act before a first fine. Overlap with Nod is real: this widens Nod from photo consent at venues to all customer data. The Indian date comes from a law blog, not the Gazette. Penalty maximums do not show actual cost to small firms.

**Score:** reach 5, evidence 3, edge 4, services 5, working tool 4, fresh 3 = **24 / 30**. Judgement, not customer evidence.

## Problem 2: Online stores in Brazil are losing Pix payments to swapped QR codes and fake receipts

**The evidence.**
- Kaspersky reported malware on 90 Brazilian online stores that swaps the shop's Pix QR code and "copia e cola" code for the criminals' code at checkout. The buyer sees no change. The shop's system never registers the payment, so the order looks abandoned or pending, and the buyer usually finds out days later when delivery is late. Affected shops mainly run Magento ([Correio Braziliense, 9 September 2026](https://www.correiobraziliense.com.br/brasil/2026/09/7496817-novo-golpe-altera-qr-code-do-pix-em-lojas-virtuais-e-desvia-dinheiro.html), [news]; [Olhar Digital, 8 September 2026](https://olhardigital.com.br/2026/09/08/seguranca/novo-virus-altera-qr-code-do-pix-em-compras-online-no-brasil/), [news]). Correio says the campaign has been active since June 2025 and gives no total stolen. Olhar Digital gives no start date. Neither source gives a loss figure.
- In shops, a second trick: a fake buyer sends a receipt for a scheduled Pix transfer as if it were payment, then cancels the schedule; in 2026 some fake receipts are generated by AI and sold through Telegram and WhatsApp bots ([Estado de Minas, 6 March 2026](https://www.em.com.br/nacional/2026/03/7370034-novo-golpe-do-pix-engana-comerciantes-e-dinheiro-simplesmente-some.html), [news]; it cites unnamed experts and gives no loss figure).
- Victims have 80 days to ask their bank for a refund through the central bank's MED mechanism, which has been mandatory since February 2026 and can trace funds across several accounts ([Prado Direito](https://pradodireito.com.br/en/brazil-pix-med-2-refunds-80-days-business-freeze-en/), [law blog]). The same page reports, from one TV interview, that nine in ten administrative refund requests are refused. That is a single-source claim and concerns victims, not shops.
- A 2025 loss figure of R$6.5 billion circulates in headlines. The page behind it was withdrawn pending review ([Clearing Post](https://clearingpost.com/insights/bcb-pix-med-2-fraud-recovery-mandatory-2026/)), so we do not use it.

**Who hurts.** Small online stores, marketplace sellers and market stalls that take Pix. The shop loses goods and money and then loses the buyer's trust.

**Why now.** The checkout malware report is from September 2026 and the infection is described as active. MED 2.0 changed how recovery works in February 2026, so shops and buyers are both learning new rules.

**What is broken in the current options.** The advice is a list of habits: check the bank statement, not the receipt; validate the QR code on the server; use multi-factor login for admin; keep Magento updated (Correio, Kaspersky via Olhar Digital). Small shops have no one to do it and no screen that makes the habit easy.

**Our edge.** Our cybersecurity background. This is also the same family as Official (run 01), which is about impersonation in Africa. This one is shop-side checkout and till checks in Brazil.

**Direction (one line).** A buyer-facing checkout check and a nightly payment match for small online stores. The full flows are held back in the Project.

**Limits.** Promise a shop will not be hit, clean an infected store, replace the bank's or the platform's fraud tools, give legal advice on refunds or liability, or confirm payment from a screenshot.

**Services:** 02 web (checkout screen), 03 app (the match sheet), 05 automation (nightly match), 06 agent (the lane above), 01 brand (counter card), 07 content (short fraud explainers in Portuguese for shops). Six of seven. Our cybersecurity background is the edge.

**Cheapest proof test.** Build the checkout screen and the match sheet as a concept for an invented store. Show it to five people who run small online shops or market stalls that take Pix (the founder decides who, we contact no one). Ask: has this happened to you, what would you check now, would you put this card at your till.

**Honest risk.** Payment platforms and banks may add the same recipient-name check; shops may not pay for a checkout change; malware cases are few so far (90 stores in one report). Portuguese content needs a native check before anything is shown. Fit with the founder's Africa-first plan is weaker, although the same idea works for Kenyan and Nigerian shops on mobile money.

**Score:** reach 4, evidence 3, edge 4, services 5, working tool 3, fresh 3 = **22 / 30**. Judgement, not customer evidence.

## Rules that change how we build (apply to every job)
1. **Every form we build explains its purpose in one line and offers a way out.** Collect only what the purpose needs, say why in plain words, and give a working link to withdraw. This is good practice anywhere and matches the Indian rules as summarised by a law blog. We do not claim it makes any client compliant.
2. **Any checkout we build shows the recipient before the buyer pays, and the payment code is validated on the server.** Kaspersky's finding is that swapped codes were invisible to buyers and shops. Admin logins use multi-factor sign-in.
3. **No agent we build ever confirms payment from an image or PDF.** Fake receipts are now sold as a service (Estado de Minas). A person checks the account.

## Watch list (seen, not pursued this week, with reasons)
- **Indonesia, marketplace seller licences.** A 2026 trade regulation (Permendag 19/2026) has been in force since 8 June 2026, requires marketplaces to reject sellers without a business number (NIB), and gives sellers already on a platform 18 months, so around December 2027 ([Nusantara DFDL](https://www.nusantaradfdl.com/insights/content-hub/indonesia-ecommerce-regulation-permendag-19-2026/), [law blog]; [IzinBeres](https://www.izinberes.com/en/blog/marketplace-seller-licence-permendag-19-2026.html), [vendor]; we did not read the official text). Getting a number through the government portal carries no government fee per the vendor page. Little here needs design, and the deadline is a year out.
- **Indonesia, fake QR stickers on shop counters.** Bank Indonesia is reported to have warned about it in February 2026, but the only page we could read was a design agency's blog, and its main figures (a 160% rise, 43% of attacks on small firms) are unsourced ([Wardigi](https://wardigi.com/blog/article/quishing-qris-stiker-qr-palsu-umkm-2026), [vendor]). For scale, the financial regulator's anti-scam centre received 432,637 fraud complaints from 22 November 2024 to 14 January 2026, with Rp9.1 trillion in reported losses and Rp161 billion returned to 1,070 victims ([OJK](https://ojk.go.id/id/berita-dan-kegiatan/siaran-pers/Pages/IASC-Berhasil-Kembalikan-Rp161-Miliar-Dana-Masyarakat-Korban-Scam.aspx), [official]). That is all scams, not shop stickers. The counter card in Problem 2 would carry over.
- **Philippines, e-invoicing.** One tax-software page gives 30 April 2027 as the deadline and 1 May 2027 as the first issue date, and also gives 31 December 2026 elsewhere, which conflicts. It lists large taxpayers, e-commerce businesses and sales above PHP 1 billion in the first group, and exempts micro taxpayers under PHP 3 million ([ClearTax](https://www.cleartax.com/ph/philippines-e-invoicing), [vendor]). Our edge is weak, as with the Gulf and Nigerian e-invoicing items in run 01.
- **India, cash on delivery returns.** A logistics vendor reports a 37.51% return rate on cash on delivery against 5.28% prepaid, and about ₹350 per returned order on a ₹1,200 order (own network and cost model, no method published) ([ClickPost](https://www.clickpost.ai/blog/ecommerce-rto-statistics-india), [vendor]). The pain is real, but many return-reduction tools already exist and the evidence is all from vendors. A WhatsApp order-confirmation agent is the possible angle. Skip for now.
- **Mexico, tax invoice rules.** Several law firm pages describe 2026 changes to invoice review and criminal sanctions. We saw titles only and did not read them, so no figures are given.

## Recommendation
Notice first. It has the nearest hard date (India, with a Gazette check needed), real fines already in Kenya, a base we have built (the Nod consent flow), and six of seven services. Till check second: a good fit for our cybersecurity edge, but its evidence is thinner and it is close to Official. One product idea a week, so the founder picks. Because Notice widens Nod, the founder may prefer to fold it into Nod rather than start a new idea.

## Gaps in this run (honest)
- Covered: India, Kenya, Brazil, Indonesia, the Philippines in part. Not read or not covered: Japan, South Korea, Australia (the scam law and the under-16 social media rules were searched, not read), Mexico beyond titles, Vietnam, Thailand, Colombia, Argentina, Chile.
- Sectors this run: privacy and public services, payments and retail. Health, education, agriculture and logistics got no new problem this run.
- Second-hand figures: the India start date (law blog), the Kenya fines and the renewal notice (news and a law blog), all India return-rate and cost figures (vendor), the Indonesian regulator rule dates (law blog and vendor), and the Kenyan registration fees. Some pages came from stored copies, not live pages. No Indian or Brazilian official text was read in full.
- The Brazilian malware report is from the security firm through two news sites; we did not read Kaspersky's own report.
- No real person has been asked anything yet.

## Next runs (rotation)
Run 03: tourism, hospitality and real estate in Africa and the Gulf (our core market), new problems only. Run 04: Europe and North America, including German-speaking markets. Then repeat with Asia-Pacific and Latin America again, adding health, education and agriculture, and always checking `brand/ideas/` and the project docs first.
