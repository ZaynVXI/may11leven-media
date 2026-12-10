---
name: weekly-problems-01
description: Weekly worldwide problem research, run 01. Rule-driven deadlines in the EU, the Gulf and Africa, matched to our services with specific builds, limits and proof tests. Read before choosing the next product idea.
---

# Weekly problem research, run 01

Zayn's brief: every week, research real problems worldwide and see how our services can solve them with real solutions, not generic ones. This run looked at problems with a hard rule or deadline behind them, because those give a buyer a reason to act now. Everything here is research. Nothing has been tested with real people, and no claim below is about a result we produced.

How to read the scores: same six criteria as the earlier scans (reach, evidence, our edge, services, working tool, fresh), 1 to 5 each, out of 30. They are judgement, not customer evidence.

## What the earlier scans already cover (so this run doesn't repeat them)
Nod (photo consent), Ally (EU accessibility), Receipt (Kenya eTIMS), Encore (artists), Direct (Gulf ordering), Found (AI search), Scout, Brief, Fair, and the hotel, school, clinic, barber and coffee concepts. Gaps this run aims at: our cybersecurity edge, coffee and cocoa export, and rules that change how we build AI agents.

## Problem 1: Coffee and cocoa lots must be traceable to farms (EUDR)
**The rule.** From 30 December 2026 an operator placing coffee on the EU market must prove it does not come from land deforested after 31 December 2020. Large and medium operators start then, micro and small ones on 30 June 2027 ([Coolset](https://www.coolset.com/academy/the-eu-deforestation-regulation-eudr-what-businesses-need-to-know-and-do), [Coolx](https://coolx.earth/en/blog/eudr-and-coffee-a-practical-guide-for-exporters-and-importers)). A simplification review in April 2026 was meant to cut annual compliance costs by about 75% and gave no further delay ([TRST01](https://trst01.com/blogs/coffee-traceability)).
**Who hurts.** Exporters and washing stations who must hand their EU buyers farm-level evidence. About 85% of the world's 12.5 million coffee farms are smallholdings ([Coolx](https://coolx.earth/en/blog/eudr-and-coffee-a-practical-guide-for-exporters-and-importers)). On 2 December, a trade site reported the EU buys about 30% of Ethiopia's coffee exports and that readiness among millions of smallholders is a worry ([Birr Metrics](https://birrmetrics.com/coffee-exporters-have-28-days-before-europes-new-coffee-import-requirements-take-effect/)).
**Where it breaks.** Farm GPS data often exists, but the link from those farms to one export lot is lost at processing ([OriginTrace](https://origintrace.trade/blog/eudr-compliance-deadline-2026-exporters-guide)).
**Our hypothesis (not a finding).** The washing station is the weakest link in East Africa, and the people there lack a simple tool. We have not checked this with anyone.

**What we would build (specific).**
1. A lot page for every export lot: which farms (grouped, never exact home locations), which station, which days, in plain language, plus a one-page evidence sheet the importer can attach.
2. A delivery log the station fills in on a phone or WhatsApp: farmer ID, weight, time. The lot page builds itself from it. This is the same idea as our Same Day mark, a log where every point is a farm, so the concept already exists in our portfolio.
3. A QR on the bag that opens a calm, consumer-facing version of the same page.
4. A small social content series for the exporter's own EU buyers.

**What we will not do.** Certify that anything is deforestation-free (that needs satellite checks and a geospatial partner), file EU declarations for anyone, or give legal advice.
**Proof test.** Build the lot page for Same Day as a concept. Show it to two people who handle EUDR paperwork and ask what is missing. Ask five exporters what data their buyers are already asking for.
**Services:** web, app, AI automation, AI agent (the intake), packaging (the bag QR), brand, social content. Six of seven.
**Score:** reach 4, evidence 5, edge 3, services 5, working tool 3, fresh 4 = **24 / 30**. Risk: compliance vendors already sell geolocation tools, so we sell craft and the station-level workflow, not a platform.

## Problem 2: Small businesses get impersonated, and customers can't tell what's real
**The evidence.**
- INTERPOL's 2026 African assessment says mobile money fraud is the most prevalent scam type, named by 97% of responding countries ([Mishcon](https://www.mishcon.com/news/cybercrime-threats-to-africa-in-2026)); it also reports African cybercrime losses more than doubled in 2025 to USD 484 million ([Yen](https://yen.com.gh/entertainment/309144-ghanaians-lost-13-million-mobile-money-fraud-months-interpol-discloses/)).
- Kenya: mobile money fraud losses reached Sh1.09 billion from January to November 2026, up 15.9% on the same period of 2025 ([The Standard](https://www.standardmedia.co.ke/sports/amp/business/2001563125/banks-lose-sh19bn-to-fraud-as-mobile-money-scams-rise)).
- Trust is now the buying factor: TransUnion's H1 2026 report found personal data security has overtaken product quality as the top factor African consumers weigh when choosing whom to transact with, and a third of those who lost money were caught by third-party seller scams on otherwise legitimate platforms ([Microsoft News](https://news.microsoft.com/source/emea/features/trust-is-the-real-currency-of-africas-digital-economy/)).
- Business-side: ESET Africa lists marketplace scams, supplier-invoice redirection and impersonation among the threats that remain widespread ([The Star](https://www.the-star.co.ke/business/2025-12-04-cyber-attacks-on-rise-as-fraudster-target-christmas-goodies-report)). December is a peak month, with holiday, travel and back-to-school spending ([The Independent, Uganda](https://www.independent.co.ug/fraud-rises-as-africas-mobile-money-peaks)).

**Who hurts.** A shop, salon, school, tour operator or exporter that takes payments by mobile money and whose name gets copied by fake pages or fake pay requests. The customer pays the wrong person and blames the business.

**What we would build (working name: Official).**
1. **One official page per business.** The only till, paybill and bank details, WhatsApp numbers and social handles it will ever use, plus a plain line: "We will never ask you to send money to a personal number." Printed as a QR on the counter, receipts and packaging.
2. **A narrow WhatsApp checker.** A customer forwards a number or message; the agent answers only from the business's official list ("This number is on our list" or "This number is not ours"), never gives general advice, and hands off to a person. One lane only.
3. **A staff card.** Five rules for refunds, changed bank details and urgent payment requests, including a call-back rule.
4. **A recognisable mark.** One consistent verified look, so the real thing is easy to spot.
5. **Seasonal scam-warning content** for the festive weeks, in plain English.

**What we will not do.** Stop SIM swaps, replace the telecom's or a bank's fraud systems, or promise safety. The agent must pass our red-team tests (`after-hours-guardrails.md`) before anyone sees it.
**Proof test.** Build it for a concept business. Paper-test with five shop owners: would you put the QR on your counter, what would stop you, would customers scan it?
**Services:** web, brand, AI agent, AI automation (the list), social content, plus our cybersecurity background. Five of seven, and it fills the cybersecurity gap the earlier scans named.
**Score:** reach 5, evidence 4, edge 4, services 5, working tool 4, fresh 4 = **26 / 30**. Risk: banks and telecoms run awareness campaigns, so we position it as the business's own proof of identity, not a general warning.

## Rules that change how we build (apply to every job)
1. **Every AI agent gets one written lane.** WhatsApp banned general-purpose AI chatbots from its Business API from 15 January 2026, while customer-service AI for FAQs, bookings and order tracking is allowed ([respond.io](https://respond.io/blog/whatsapp-chatbot-policy-2026), [TechCrunch](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform)). Meta keeps discretion over what counts as general-purpose ([TechRadar](https://www.techradar.com/sg/ai-platforms-assistants/meta-will-ban-rival-ai-chatbots-from-whatsapp)). So every agent we sell has a named lane and stays in it. This also matches our guardrails.
2. **Every chat agent tells people it is AI, well.** The EU AI Act's transparency duties (Article 50) have applied since 2 August 2026, including telling users they are talking to an AI system; the marking duty for providers already on the market runs to 2 December 2026 ([Chambers](https://chambers.com/articles/ai-act-new-rules-on-reporting-the-use-of-ai-and-labelling-ai-generated-content-2), [Usercentrics](https://usercentrics.com/knowledge-hub/eu-ai-act-high-risk-delay-article-50-transparency-consent/)). Design task for us: a short, friendly AI disclosure that doesn't ruin the experience. Our no-AI-imagery rule also means we have nothing to label on the visual side. We give no legal advice, so clients confirm with their lawyer.

## Watch list (not pursued this week, with reasons)
- **UAE e-invoicing.** Businesses of Dh50 million or more must appoint an accredited provider by 30 October 2026 and switch on 1 January 2027; smaller ones appoint by 31 March 2027 and switch on 1 July 2027 ([Khaleej Times](https://www.khaleejtimes.com/business-technology-review/from-readiness-to-implementation-7-steps-uae-smes-should-take-for-e-invoicing)). At the time of one Gulf News report, 65 providers were listed as accredited ([Gulf News](https://gulfnews.com/amp/story/business%2Fbanking%2Fuae-e-invoicing-deadline-businesses-have-until-october-30-to-meet-first-requirement-1.500726869)). Our edge is weak; at most an explainer series. Score 2 on edge.
- **Nigeria e-invoicing.** Medium firms (₦1 to 5 billion) go live from July 2026 with enforcement in January 2027; small firms roll out in 2027 with enforcement in 2028 ([TechCabal](https://techcabal.com/2026/04/16/all-you-need-to-know-about-e-invoicing-in-nigeria/)). Kenya, Zambia, Ghana, Rwanda, Egypt and South Africa are adopting similar systems ([Vanguard](https://www.vanguardngr.com/?p=2899728)). This is a way to take Receipt beyond Kenya in 2027, not a new idea.
- **EU packaging law (PPWR).** Applies from 12 August 2026; every packaging type needs a declaration of conformity and technical file ([ERP](https://erp-recycling.org/uk/news-and-events/2026/08/ppwr-compliance-key-eu-packaging-rules-from-12-august-2026/)). From 2030, small hotel shower gels and hospitality portion packs are prohibited ([CMS](https://cms.law/en/aut/publication/ppwr-new-eu-packaging-law-now-applicable-what-manufacturers-and-retailers-need-to-know)). Mostly legal work now. The refill-design angle for hotels is worth revisiting before 2030.
- **Counterfeit medicines.** Real and large (WHO reported 42% of fake medicines logged from 2013 to 2017 came from Africa, though the same article questions how reliable such figures are; [MyJoyOnline](https://www.myjoyonline.com/fake-drugs-how-bad-is-africaaes-counterfeit-medicine-problem/)), but Kenya's regulator is building its own track-and-trace ([The Standard](https://standardmedia.co.ke/business/amp/health-science/article/2001555531/kenya-tightens-war-on-fake-drugs-with-a-medicine-tracking-system)) and incumbents exist. Skip.

## Recommendation
Official first (it is December, the buildable part is small, and it fills our cybersecurity gap), Lot second (tied to Same Day, with a longer window to June 2027). One product idea a week, so Zayn picks.

## Gaps in this run (honest)
Not covered: Asia-Pacific, Latin America, North America. Sources are news and vendor blogs, so several figures are second-hand; the Kenyan SIM-swap surge and fake-SIM counts come from vendor or secondary reports and are left out of the scores. No real person has been asked anything yet.

## Next runs (rotation)
Run 02: Asia-Pacific and Latin America, small-business problems with a design or AI fix. Run 03: tourism, hospitality and real estate in Africa and the Gulf (our core market), with new problems only. Run 04: Europe and North America, including German-speaking markets. Then repeat, always checking `brand/ideas/` and the project docs first so nothing repeats.
