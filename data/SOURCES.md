# Sources

Where every row in this repository came from. All pulls and checks were made on 2026-12-14. This file is written by `tools/build_sources_doc.py`; do not edit it by hand.

## How a row shows its source

| Collection | Fields that carry the source |
|---|---|
| `sources/registry.jsonl`, `registry.csv` | `url` (the document), `org` and `org_en` (publisher), `checked` (date read), `license` (reuse line printed on the page), `fetch_note` (which copy was read when the live page was blocked), `review` and `review_note` (result of the second reading) |
| `literature/index.jsonl.gz`, `index_crossref.jsonl.gz` | `via` (the service the record was pulled from), `record_url` (the record or DOI page), `retrieved` (date), `journal`, `doi`, `pmid` |

## Services the rows were pulled from

| Service | Address | What was taken | Rows | Access and terms as found |
|---|---|---|---|---|
| Europe PMC | https://www.ebi.ac.uk/europepmc/webservices/rest/search | identifiers, title, journal, year, language, subject headings and license flag of papers that mention dogs | 188,969 papers | open REST service, no key; abstracts and full text were not copied |
| Crossref | https://api.crossref.org/journals/{issn}/works | DOI, title, original-language title, journal, year of every article in 569 veterinary and pet journals; papers whose title names dogs were kept | 33,839 papers | open REST service, no key; the public pool allowed 5 requests a second and the script sent 1 |
| JaLC (Japan Link Center) | https://api.japanlinkcenter.org | DOI, Japanese and English title, journal, year for Japanese small-animal journals that register DOIs only at JaLC | 1,176 papers | open REST service, no key; the general data service terms (in force 2025-11-19, Article 5) let DOI, bibliographic data and URI be used freely for any purpose; abstracts were not taken |
| The publishers' own pages | the `url` of each registry row | the row describes the document; the document stays with its publisher | 1,551 registry rows from 689 publishers | each row's `license` column quotes the reuse line on the page, or says not stated |
| Internet Archive Wayback Machine | https://web.archive.org | an archived copy, read when the live page blocked the download; the snapshot address is in `fetch_note` | 53 registry rows | public archive, read only |
| e-Gov law API, Japan | https://laws.e-gov.go.jp/api/2/law_data/{law_id} | statute text, to check the row | 8 registry rows | government open API, no key |
| Hong Kong e-Legislation | https://www.elegislation.gov.hk | the official RTF copy of an ordinance | 3 registry rows | government site |
| Dutch official publications repository | https://repository.officiele-overheidspublicaties.nl | the XML copy of a statute | 1 registry row | government site |
| City and state open-data portals (Socrata) | `/api/views/{id}.json` on each portal | dataset description and row count | 11 registry rows | open-data portals, no key |

Not used, and why: J-STAGE WebAPI (its terms forbid keeping a bulk copy), OpenAlex and KCI (a key is required), CNKI (paid), law.go.kr open API (a registered key is required).

## Paper index by source

| Service | Papers in the index | Of which about dogs people keep (`scope` kept) |
|---|---|---|
| Europe PMC | 188,969 | 121,202 |
| Crossref | 33,839 | 33,677 |
| JaLC (Japan Link Center) | 1,176 | 1,175 |

Every journal with its paper count is in `literature/journals.csv` (4,851 journals). The 40 largest:

| Journal | Kept papers | Pulled from |
|---|---|---|
| Journal of the American Veterinary Medical Association | 10,515 | Europe PMC 8,795; Crossref 1,720 |
| The Veterinary record | 5,193 | Europe PMC 5,193 |
| Journal of veterinary internal medicine | 3,784 | Europe PMC 3,784 |
| American journal of veterinary research | 3,773 | Europe PMC 3,773 |
| The Journal of small animal practice | 3,659 | Europe PMC 3,659 |
| Frontiers in veterinary science | 2,726 | Europe PMC 2,726 |
| Animals : an open access journal from MDPI | 2,372 | Europe PMC 2,372 |
| The Veterinary clinics of North America. Small animal practice | 2,344 | Europe PMC 2,344 |
| Veterinary surgery : VS | 2,221 | Europe PMC 2,221 |
| The Journal of veterinary medical science | 2,207 | Europe PMC 2,207 |
| The Canadian veterinary journal = La revue veterinaire canadienne | 2,106 | Europe PMC 2,106 |
| Veterinary radiology & ultrasound : the official journal of the American College of Veterinary Radiology and the International Veterinary Radiology Association | 1,890 | Europe PMC 1,890 |
| Veterinary journal (London, England : 1997) | 1,724 | Europe PMC 1,724 |
| Journal of the American Animal Hospital Association | 1,622 | Europe PMC 1,588; Crossref 34 |
| Veterinary parasitology | 1,589 | Europe PMC 1,589 |
| Veterinary pathology | 1,539 | Europe PMC 1,539 |
| BMC veterinary research | 1,518 | Europe PMC 1,518 |
| American Journal of Veterinary Research | 1,472 | Crossref 1,472 |
| Australian veterinary journal | 1,439 | Europe PMC 1,439 |
| Research in veterinary science | 1,417 | Europe PMC 1,417 |
| Veterinary dermatology | 1,377 | Europe PMC 1,377 |
| PloS one | 1,370 | Europe PMC 1,370 |
| Veterinary and comparative orthopaedics and traumatology : V.C.O.T | 1,301 | Europe PMC 1,301 |
| (no journal named) | 1,224 | Europe PMC 1,223; Crossref 1 |
| Journal of the Japan Veterinary Medical Association | 1,215 | Crossref 1,215 |
| Veterinary Record Case Reports | 1,197 | Crossref 1,197 |
| Veterinary clinical pathology | 1,188 | Europe PMC 1,188 |
| Veterinary ophthalmology | 1,186 | Europe PMC 1,186 |
| Veterinary sciences | 1,170 | Europe PMC 1,170 |
| Veterinary and comparative oncology | 1,136 | Europe PMC 1,136 |
| Parasites & vectors | 1,075 | Europe PMC 1,075 |
| Journal of veterinary emergency and critical care (San Antonio, Tex. : 2001) | 1,073 | Europe PMC 1,073 |
| Journal of Small Animal Practice | 1,048 | Crossref 1,042; Europe PMC 6 |
| Veterinary anaesthesia and analgesia | 996 | Europe PMC 996 |
| Journal of Veterinary Behavior | 978 | Crossref 977; Europe PMC 1 |
| Tijdschrift voor diergeneeskunde | 934 | Europe PMC 934 |
| Journal of comparative pathology | 915 | Europe PMC 915 |
| Arquivo Brasileiro de Medicina Veterinária e Zootecnia | 903 | Crossref 903 |
| Journal of veterinary diagnostic investigation : official publication of the American Association of Veterinary Laboratory Diagnosticians, Inc | 898 | Europe PMC 898 |
| Veterinary medicine, small animal clinician : VM, SAC | 872 | Europe PMC 872 |

## Registry publishers by country

1,551 rows from 689 publishers in 103 country and region codes (INT is an international body, EU the European Union). The same list as a spreadsheet is `sources/publishers.csv`. The address of every single document is the `url` column of `sources/registry.csv`.

### US (213 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| American Animal Hospital Association (AAHA) | American Animal Hospital Association | 15 | guideline | www.AAHA.org, www.aaha.org |
| Cornell University College of Veterinary Medicine, Riney Canine Health Center |  | 15 | expert_org | www.vet.cornell.edu |
| U.S. Food and Drug Administration, Center for Veterinary Medicine (FDA CVM) | U.S. Food and Drug Administration, Center for Veterinary Medicine | 10 | official_guidance | www.fda.gov |
| American College of Veterinary Internal Medicine (ACVIM) | American College of Veterinary Internal Medicine | 9 | guideline | pmc.ncbi.nlm.nih.gov |
| American Veterinary Society of Animal Behavior |  | 7 | guideline | avsab.org |
| American Heartworm Society (AHS) | American Heartworm Society | 5 | guideline, dataset, expert_org | d3ft8sckhnqim2.cloudfront.net, www.heartwormsociety.org |
| Merck Veterinary Manual (MSD Veterinary Manual), pet owner version | Merck & Co., Inc. (MSD Veterinary Manual) | 5 | expert_org | www.merckvetmanual.com |
| Tufts University Cummings School of Veterinary Medicine |  | 5 | expert_org | sites.tufts.edu, vet.tufts.edu |
| Companion Animal Parasite Council (CAPC) | Companion Animal Parasite Council | 4 | guideline, dataset | capcvet.org |
| MSD Veterinary Manual (Merck & Co., Inc., Rahway, NJ, USA) |  | 4 | expert_org, guideline | www.merckvetmanual.com, www.msdvetmanual.com |
| Orthopedic Foundation for Animals (OFA) | Orthopedic Foundation for Animals | 4 | expert_org, dataset, guideline | ofa.org, www.ofa.org |
| USDA Animal and Plant Health Inspection Service (APHIS) | U.S. Department of Agriculture, Animal and Plant Health Inspection Service | 4 | official_guidance | direct.aphis.usda.gov |
| Zenodo, record deposited by the study authors | Zenodo (CERN) record | 4 | dataset | zenodo.org |
| ASPCA Animal Poison Control Center |  | 3 | official_guidance | www.aspca.org |
| Association for Pet Obesity Prevention (APOP) | Association for Pet Obesity Prevention | 3 | expert_org, dataset | www.petobesityprevention.org |
| U.S. Centers for Disease Control and Prevention (CDC) | Centers for Disease Control and Prevention | 3 | official_guidance | www.cdc.gov |
| U.S. Food and Drug Administration |  | 3 | official_guidance | www.fda.gov |
| ASPCA (ASPCApro) |  | 2 | guideline | www.aspcapro.org |
| ASPCA (Animal Poison Control Center) | American Society for the Prevention of Cruelty to Animals | 2 | official_guidance | www.aspca.org |
| Banfield Pet Hospital (Mars, Incorporated) | Banfield Pet Hospital | 2 | industry | www.banfield.com |
| Certification Council for Professional Dog Trainers |  | 2 | guideline | www.ccpdt.org |
| City of Austin, Texas (Austin Animal Center) | City of Austin, Texas | 2 | dataset | data.austintexas.gov |
| City of Dallas Animal Services | Dallas Animal Services | 2 | dataset | www.dallasopendata.com |
| Dog Aging Project (University of Washington, Texas A&M) | Dog Aging Project | 2 | dataset | data.dogagingproject.org, dogagingproject.org |
| Lap of Love Veterinary Hospice |  | 2 | expert_org | www.lapoflove.com |
| New York City Department of Health and Mental Hygiene | NYC Department of Health and Mental Hygiene | 2 | dataset | data.cityofnewyork.us |
| Orthopedic Foundation for Animals |  | 2 | expert_org | ofa.org |
| Pet Poison Helpline |  | 2 | industry, official_guidance | www.petpoisonhelpline.com |
| RECOVER Initiative (VECCS and ACVECC) |  | 2 | guideline, expert_org | recoverinitiative.org |
| The Ohio State University Veterinary Medical Center, Honoring the Bond Program |  | 2 | expert_org | vmc.vet.osu.edu |
| U.S. Environmental Protection Agency |  | 2 | official_guidance | www.epa.gov |
| U.S. Food and Drug Administration, Center for Veterinary Medicine | U.S. Food and Drug Administration | 2 | official_guidance, dataset | animaldrugsatfda.fda.gov, www.fda.gov |
| University of Pennsylvania School of Veterinary Medicine |  | 2 | peer_reviewed | vetapps.vet.upenn.edu, www.vet.upenn.edu |
| University of Texas at Arlington (ArlingtonCL2 on Hugging Face) | University of Texas at Arlington (ArlingtonCL2) | 2 | dataset | huggingface.co |
| American Heartworm Society |  | 1 | dataset | heartwormsociety.org |
| American Kennel Club |  | 1 | expert_org | www.akc.org |
| American Pet Products Association (APPA) | American Pet Products Association | 1 | industry | www.americanpetproducts.org |
| American Red Cross |  | 1 | expert_org | www.redcross.org |
| American Society for the Prevention of Cruelty to Animals | ASPCA | 1 | expert_org | www.aspca.org |
| American Veterinary Dental College |  | 1 | guideline | afd.avdc.org |
| American Veterinary Medical Association |  | 1 | guideline | www.avma.org |
| American Veterinary Medical Association (AVMA) | American Veterinary Medical Association | 1 | guideline | www.avma.org |
| Antech Diagnostics |  | 1 | industry | www.antechdiagnostics.com |
| Arlington Computational Linguistic Lab (ArlingtonCL2) |  | 1 | dataset | huggingface.co |
| Banfield Pet Hospital (Mars Veterinary Health) | Banfield Pet Hospital | 1 | industry | www.banfield.com |
| CCDS Working Group (Journal of the American Veterinary Medical Association) |  | 1 | peer_reviewed | www.ebi.ac.uk |
| California Office of Environmental Health Hazard Assessment (OEHHA) |  | 1 | official_guidance | oehha.ca.gov |
| Center for Pet Safety |  | 1 | industry | centerforpetsafety.org |
| City of Baton Rouge, Animal Control and Rescue Center | Baton Rouge Animal Control and Rescue Center | 1 | dataset | data.brla.gov |
| City of Cambridge, Massachusetts Animal Commission | City of Cambridge Animal Commission | 1 | dataset | data.cambridgema.gov |
| City of Los Angeles Department of Animal Services |  | 1 | dataset | data.lacity.org |
| City of Norfolk, Virginia, Norfolk Animal Care and Adoption Center | City of Norfolk General Services | 1 | dataset | data.norfolk.gov |
| City of Seattle |  | 1 | dataset | data.seattle.gov |
| Colorado State University Veterinary Health System |  | 1 | expert_org | csuveterinaryhealth.org |
| Colorado State University Veterinary Teaching Hospital |  | 1 | guideline | csuveterinaryhealth.org |
| Cornell University College of Veterinary Medicine |  | 1 | expert_org | www.vet.cornell.edu |
| Cornell University College of Veterinary Medicine, Animal Health Diagnostic Center |  | 1 | expert_org | www.vet.cornell.edu |
| Cornell University Richard P. Riney Canine Health Center | Cornell University College of Veterinary Medicine, Richard P. Riney Canine Health Center | 1 | expert_org | www.vet.cornell.edu |
| Cornell University, Clinical Pathology |  | 1 | expert_org | eclinpath.com |
| County of Sonoma Department of Health Services (Animal Services) | County of Sonoma Department of Health Services | 1 | dataset | data.sonomacounty.ca.gov |
| Darwin's Ark (community science nonprofit) | Darwin's Ark | 1 | dataset | darwinsark.org |
| Dog Aging Project (GitHub repository dogagingproject/dataRelease) | Dog Aging Project | 1 | dataset | github.com |
| Dog Aging Project (University of Washington, Texas A&M University) | Dog Aging Project | 1 | peer_reviewed | dogagingproject.org |
| Dog Aging Project data in Harvard Dataverse | Dog Aging Project (Harvard Dataverse deposit) | 1 | dataset | dataverse.harvard.edu |
| Dove Lewis Emergency Animal Hospital |  | 1 | expert_org | www.dovelewis.org |
| Dryad deposit by the study authors | Dryad (study authors) | 1 | dataset | datadryad.org |
| Duke University (Coursera) |  | 1 | expert_org | www.coursera.org |
| Duke University, Department of Evolutionary Anthropology |  | 1 | peer_reviewed | evolutionaryanthropology.duke.edu |
| Duke University, University of Arizona and partner institutions (Salomons, Hare, MacLean et al.), hosted on Zenodo and Dryad |  | 1 | dataset | zenodo.org |
| Electronic Code of Federal Regulations, 42 CFR 71.51 (Dogs and cats) | U.S. Code of Federal Regulations | 1 | law | www.ecfr.gov |
| Electronic Code of Federal Regulations, 9 CFR Part 3 Subpart A (Animal Welfare Act standards for dogs and cats) | U.S. Code of Federal Regulations | 1 | law | www.ecfr.gov |
| Google Research (AudioSet) | Google | 1 | dataset | research.google.com |
| Harvard Dataverse replication deposit | Harvard Dataverse (study authors) | 1 | dataset | dataverse.harvard.edu |
| Harvard University, Canine Brains Project |  | 1 | peer_reviewed | sites.harvard.edu |
| Howard County, Maryland Department of Inspections, Licenses and Permits | Howard County Department of Inspections, Licenses and Permits | 1 | dataset | opendata.howardcountymd.gov |
| International Association of Animal Behavior Consultants |  | 1 | guideline | iaabc.org |
| Karen Pryor Academy |  | 1 | guideline | karenpryoracademy.com |
| Latham Foundation (reprint of Dr. Alice Villalobos) |  | 1 | expert_org | sahumane.org |
| Merck & Co., Inc., Rahway, NJ, USA (MSD) |  | 1 | expert_org | www.msdvetmanual.com |
| Morris Animal Foundation |  | 1 | peer_reviewed | www.morrisanimalfoundation.org |
| Morris Animal Foundation, Golden Retriever Lifetime Study Data Commons | Morris Animal Foundation | 1 | dataset | datacommons.morrisanimalfoundation.org |
| NCBI Datasets, dog reference genome | National Center for Biotechnology Information | 1 | dataset | www.ncbi.nlm.nih.gov |
| National Academies Press |  | 1 | peer_reviewed | www.nap.edu |
| New York State Department of Health, Wadsworth Center Rabies Laboratory | New York State Department of Health, Wadsworth Center | 1 | dataset | health.data.ny.gov |
| North American Pet Health Insurance Association (NAPHIA) | North American Pet Health Insurance Association | 1 | industry | www.naphia.org |
| Ohio State University Indoor Pet Initiative | The Ohio State University College of Veterinary Medicine | 1 | expert_org | indoorpet.osu.edu |
| Pet Disease Alerts |  | 1 | dataset | www.petdiseasealerts.org |
| Petfinder API v2 | Petfinder | 1 | dataset | www.petfinder.com |
| Royal Canin |  | 1 | industry | my.royalcanin.com |
| Shelter Animals Count |  | 1 | dataset | www.shelteranimalscount.org |
| Socrata Open Data Discovery API | Tyler Technologies (Socrata) | 1 | dataset | api.us.socrata.com |
| Stanford Vision Lab, Stanford University | Stanford Vision Lab | 1 | dataset | vision.stanford.edu |
| Texas A&M University College of Veterinary Medicine |  | 1 | expert_org | vetmed.tamu.edu |
| The Ohio State University Veterinary Medical Center, Pharmacy |  | 1 | expert_org | vmc.vet.osu.edu |
| Tufts University Cummings School of Veterinary Medicine, Nutrition Service | Tufts University Cummings School of Veterinary Medicine | 1 | expert_org | vetnutrition.tufts.edu |
| U.S. Department of Agriculture, Agricultural Research Service (FoodData Central) | U.S. Department of Agriculture, Agricultural Research Service | 1 | dataset | fdc.nal.usda.gov |
| U.S. Department of Homeland Security, Ready.gov / FEMA |  | 1 | official_guidance | www.ready.gov |
| U.S. Food and Drug Administration (openFDA) | U.S. Food and Drug Administration | 1 | dataset | open.fda.gov |
| UConn Extension, University of Connecticut |  | 1 | expert_org | extension.uconn.edu |
| University of California, Davis, California Veterinary Emergency Team |  | 1 | guideline | cvet.sf.ucdavis.edu |
| University of Minnesota Libraries Publishing (Margaret Root Kustritz) |  | 1 | expert_org | open.lib.umn.edu |
| University of Minnesota Libraries Publishing (Sheila M.F. Torres) |  | 1 | expert_org | open.lib.umn.edu |
| University of Missouri Veterinary Health Center |  | 1 | expert_org | vhc.missouri.edu |
| University of Pennsylvania School of Veterinary Medicine (C-BARQ) | University of Pennsylvania, Center for the Interactions of Animals and Society | 1 | dataset | vetapps.vet.upenn.edu |
| Utah Department of Environmental Quality, Division of Water Quality |  | 1 | official_guidance | deq.utah.gov |
| Veterinary Information Network |  | 1 | expert_org | veterinarypartner.vin.com |
| Veterinary Oral Health Council |  | 1 | expert_org | vohc.org |
| Washington State Department of Health |  | 1 | official_guidance | doh.wa.gov |
| Washington State University, Washington Animal Disease Diagnostic Laboratory |  | 1 | expert_org | waddl.vetmed.wsu.edu |
| Wisdom Panel, Kinship (data deposited in Dryad) |  | 1 | dataset | datadryad.org |

### JP (193 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of the Environment, Japan | 環境省 | 28 | dataset, official_guidance | www.env.go.jp |
| Anicom Insurance Inc. | アニコム損害保険株式会社 | 25 | industry | www.anicom-page.com |
| Japan Pet Food Association | 一般社団法人ペットフード協会 | 17 | industry, dataset | petfood.or.jp |
| Ministry of the Environment | 環境省 | 12 | law, official_guidance | laws.e-gov.go.jp, www.env.go.jp |
| Tokyo Metropolitan Bureau of Public Health and Medical Care | 東京都保健医療局 | 10 | dataset, official_guidance | www.hokeniryo.metro.tokyo.lg.jp |
| Ministry of Health, Labour and Welfare | 厚生労働省 | 9 | official_guidance, law, dataset, guideline | laws.e-gov.go.jp, www.mhlw.go.jp |
| Japan Kennel Club | 一般社団法人ジャパンケネルクラブ | 8 | dataset, expert_org | www.jkc.or.jp |
| Ministry of the Environment, Animal Welfare and Management Office | 環境省自然環境局 総務課 動物愛護管理室 | 8 | official_guidance | www.env.go.jp |
| Japan Veterinary Medical Association | 公益社団法人 日本獣医師会 | 7 | guideline, dataset, peer_reviewed | jvma-vet.jp, www.jstage.jst.go.jp, www.nichiju.or.jp |
| University of Tokyo Veterinary Medical Center | 東京大学 附属動物医療センター | 7 | expert_org | www.vm.a.u-tokyo.ac.jp |
| Ministry of Health, Labour and Welfare, Japan | 厚生労働省 | 5 | dataset, official_guidance | www.mhlw.go.jp |
| National Veterinary Assay Laboratory, MAFF | 農林水産省 動物医薬品検査所 | 5 | dataset, official_guidance | www.maff.go.jp, www.vm.nval.go.jp |
| Tokyo Metropolitan Animal Care and Consultation Center | 東京都動物愛護相談センター | 5 | official_guidance, dataset | www.hokeniryo.metro.tokyo.lg.jp |
| Animal Quarantine Service, MAFF | 農林水産省 動物検疫所 | 3 | official_guidance | www.maff.go.jp |
| Hokkaido University Veterinary Teaching Hospital | 北海道大学動物医療センター | 3 | expert_org | www.vetmed.hokudai.ac.jp |
| Tokyo Metropolitan Government Bureau of Public Health and Medical Care | 東京都保健医療局 | 3 | official_guidance, dataset | www.hokeniryo.metro.tokyo.lg.jp |
| Japan Institute for Health Security | 国立健康危機管理研究機構 | 2 | dataset, official_guidance | id-info.jihs.go.jp |
| Japan Poison Information Center | 公益財団法人日本中毒情報センター | 2 | expert_org, dataset | www.j-poison-ic.jp |
| Ministry of Agriculture, Forestry and Fisheries and Ministry of the Environment | 農林水産省・環境省 | 2 | law | laws.e-gov.go.jp |
| Ministry of the Environment (Central Environment Council, Animal Welfare Subcommittee) | 環境省(中央環境審議会動物愛護部会) | 2 | official_guidance | www.env.go.jp |
| Nihon University Animal Medical Center (ANMEC) | 日本大学動物病院 | 2 | expert_org | hp.brs.nihon-u.ac.jp |
| Aipet Insurance Co., Ltd. (Daiichi Aipet) | アイペット損害保険株式会社 | 1 | industry | www.ipet-ins.com |
| Akita City | 秋田市 | 1 | law | www.city.akita.lg.jp |
| Ashiya City | 芦屋市 | 1 | official_guidance | www.city.ashiya.lg.jp |
| Cabinet Office Public Relations Office, Japan | 内閣府政府広報室 | 1 | dataset | www.env.go.jp |
| Daiichi Aipet Insurance Co., Ltd. | 第一アイペット損害保険株式会社 | 1 | industry | prtimes.jp |
| Food and Agricultural Materials Inspection Center | 独立行政法人農林水産消費安全技術センター（FAMIC） | 1 | official_guidance | www.famic.go.jp |
| Food and Agricultural Materials Inspection Center (FAMIC) | 独立行政法人農林水産消費安全技術センター | 1 | dataset | www.famic.go.jp |
| Fukushima Prefecture | 福島県 | 1 | official_guidance | www.pref.fukushima.lg.jp |
| Hokkaido University Laboratory of Veterinary Internal Medicine | 北海道大学獣医内科学教室 | 1 | expert_org | www.vetmed.hokudai.ac.jp |
| Ibaraki Prefecture Animal Guidance Center | 茨城県動物指導センター | 1 | official_guidance | www.pref.ibaraki.jp |
| Japan Guide Dog Association | 公益財団法人日本盲導犬協会 | 1 | expert_org | files.microcms-assets.io |
| Japanese Society of Pet Nutrition | 日本ペット栄養学会 | 1 | peer_reviewed | www.jstage.jst.go.jp |
| Japanese Society of Veterinary Cardiology | 日本獣医循環器学会 | 1 | peer_reviewed | www.jstage.jst.go.jp |
| Japanese Society of Veterinary Science | 公益社団法人 日本獣医学会 | 1 | peer_reviewed | www.jstage.jst.go.jp |
| Kawasaki City | 川崎市 | 1 | official_guidance | www.city.kawasaki.jp |
| Kobe City | 神戸市 | 1 | official_guidance | www.city.kobe.lg.jp |
| Kyoto City | 京都市 | 1 | official_guidance | www.city.kyoto.lg.jp |
| Ministry of Agriculture, Forestry and Fisheries, Japan | 農林水産省 | 1 | dataset | www.maff.go.jp |
| Ministry of the Environment (hosting a 1977 Ministry of Health and Welfare reply) | 環境省(厚生省環境衛生局の通知を掲載) | 1 | official_guidance | www.env.go.jp |
| Ministry of the Environment and Ministry of Agriculture, Forestry and Fisheries | 環境省・農林水産省 | 1 | law | laws.e-gov.go.jp |
| Nagano Prefecture | 長野県 | 1 | official_guidance | www.pref.nagano.lg.jp |
| Nagoya City Animal Welfare Center | 名古屋市動物愛護センター | 1 | official_guidance | www.city.nagoya.jp |
| Pet Food Fair Trade Council | ペットフード公正取引協議会 | 1 | industry | www.pfftc.org |
| Sakai City Animal Guidance Center | 堺市動物指導センター | 1 | dataset | www.city.sakai.lg.jp |
| Statistics Bureau of Japan | 総務省統計局 | 1 | dataset | www.stat.go.jp |
| Tokyo Metropolitan Bureau of Social Welfare and Public Health | 東京都福祉保健局 | 1 | dataset | www.hokeniryo.metro.tokyo.lg.jp |
| Yano Research Institute | 株式会社矢野経済研究所 | 1 | industry | www.yano.co.jp |
| Yokohama City Animal Care Center | 横浜市動物愛護センター | 1 | official_guidance | www.city.yokohama.lg.jp |

### INT (145 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Fédération Cynologique Internationale (FCI) | Fédération Cynologique Internationale | 32 | dataset, expert_org | dev.fci.be, www.fci.be |
| World Small Animal Veterinary Association |  | 18 | guideline | wsava.org |
| Zenodo, record deposited by the study authors | Zenodo (CERN) record | 8 | dataset | zenodo.org |
| ESCCAP (European Scientific Counsel Companion Animal Parasites) | ESCCAP | 5 | guideline | www.esccap.org |
| Pan American Health Organization (PAHO/WHO) | Organización Panamericana de la Salud (OPS/OMS) | 5 | official_guidance, guideline | www.campusvirtualsp.org, www.paho.org |
| FOUR PAWS International |  | 4 | expert_org | www.four-paws.org |
| TroCCAP, Tropical Council for Companion Animal Parasites | TroCCAP, Consejo Tropical para el Control de los Parásitos de los Animales de Compañía | 4 | guideline | www.troccap.com |
| FEDIAF (European Pet Food Industry Federation) | FEDIAF | 3 | industry | europeanpetfood.org |
| International Air Transport Association |  | 3 | guideline | www.iata.org |
| International Renal Interest Society (IRIS) | International Renal Interest Society | 3 | guideline | www.iris-kidney.com |
| World Organisation for Animal Health (WOAH) | Organisation mondiale de la santé animale | 3 | law, guideline | www.woah.org |
| Assistance Dogs International |  | 2 | guideline | assistancedogsinternational.org |
| European Commission |  | 2 | law | eur-lex.europa.eu |
| International Committee on Allergic Diseases of Animals (ICADA) | International Committee on Allergic Diseases of Animals | 2 | guideline | pmc.ncbi.nlm.nih.gov |
| International Society for Companion Animal Infectious Diseases (ISCAID) | International Society for Companion Animal Infectious Diseases | 2 | guideline | pmc.ncbi.nlm.nih.gov, www.iscaid.org |
| International Veterinary Epilepsy Task Force (IVETF) | International Veterinary Epilepsy Task Force | 2 | guideline | pmc.ncbi.nlm.nih.gov |
| Mission Rabies (Worldwide Veterinary Service) |  | 2 | expert_org | www.missionrabies.com |
| Tropical Council for Companion Animal Parasites (TroCCAP) | Tropical Council for Companion Animal Parasites | 2 | guideline | www.troccap.com |
| World Health Organization |  | 2 | official_guidance, guideline | www.who.int |
| World Small Animal Veterinary Association (WSAVA) | Associação Mundial de Veterinários de Pequenos Animais (WSAVA) | 2 | guideline | wsava.org |
| World Small Animal Veterinary Association (WSAVA) Vaccination Guidelines Group | 世界小動物獸醫師協會 (WSAVA) 疫苗接種指南小組 | 2 | guideline | wsava.org |
| World Small Animal Veterinary Association (WSAVA), Global Nutrition Committee | Associação Mundial de Veterinários de Pequenos Animais (WSAVA), Comité Global para a Nutrição | 2 | guideline | wsava.org |
| ASEAN Secretariat and World Organisation for Animal Health (WOAH) | ASEAN Secretariat; World Organisation for Animal Health | 1 | official_guidance | asean.org |
| African Journals Online (AJOL) | African Journals Online | 1 | dataset | www.ajol.info |
| ESCCAP, European Scientific Counsel Companion Animal Parasites |  | 1 | dataset | www.esccap.org |
| Eastern Africa Sub-Regional Network for Rabies Control, slides hosted by the WOAH Regional Representation for Africa | Eastern Africa Sub-Regional Network for Rabies Control (slides hosted by WOAH Regional Representation for Africa) | 1 | expert_org | rr-africa.woah.org |
| Elanco (COAST Development Group) |  | 1 | industry | my.elanco.com |
| European Commission, Directorate-General for Health and Food Safety | European Commission, DG SANTE | 1 | official_guidance | food.ec.europa.eu |
| European Food Safety Authority (EFSA), hosted on Zenodo |  | 1 | dataset | zenodo.org |
| European Parliament and Council of the EU | European Parliament and Council | 1 | law | eur-lex.europa.eu |
| FEDIAF Scientific Advisory Board |  | 1 | industry | europeanpetfood.org |
| FEDIAF, European Pet Food Industry Federation |  | 1 | industry | www.zzf.de |
| Federation Cynologique Internationale |  | 1 | guideline | www.fci.be |
| Federation of European Companion Animal Veterinary Associations | FECAVA | 1 | guideline | www.fecava.org |
| Federation of Veterinarians of Europe (FVE) |  | 1 | expert_org | fve.org |
| Figshare public API (including Royal Veterinary College VetCompass deposits) | Figshare | 1 | dataset | api.figshare.com |
| Friedrich-Alexander-Universität Erlangen-Nürnberg and partner institutions (Wilm, Fragoso, Bertram et al.), hosted on Zenodo |  | 1 | dataset | zenodo.org |
| Global Alliance for Rabies Control (GARC), with Gabonese ministries | Alliance Globale contre la Rage (GARC), avec les ministères du Gabon | 1 | official_guidance | faolex.fao.org |
| Hugging Face Datasets Hub API | Hugging Face | 1 | dataset | huggingface.co |
| ISO working group TC23/SC19/WG3 (hosted by WSAVA) |  | 1 | guideline | wsava.org |
| International Association of Animal Behavior Consultants |  | 1 | guideline | static1.squarespace.com |
| International Guide Dog Federation |  | 1 | guideline | www.igdf.org.uk |
| International Veterinary Information Service |  | 1 | peer_reviewed | www.ivis.org |
| International Veterinary Information Service (IVIS) | International Veterinary Information Service | 1 | industry | www.ivis.org |
| LeishVet group | LeishVet | 1 | peer_reviewed | www.leishvet.org |
| ManyDogs Project |  | 1 | peer_reviewed | manydogs.org |
| Pet Nutrition Alliance |  | 1 | guideline | petnutritionalliance.org |
| RECOVER Initiative (VECCS and ACVECC) |  | 1 | guideline | recoverinitiative.org |
| StanfordExtra authors (ECCV 2020 paper Who Left the Dogs Out) | StanfordExtra authors (ECCV 2020) | 1 | dataset | github.com |
| University of Padua (Banzato et al.), hosted on Zenodo |  | 1 | dataset | zenodo.org |
| WOAH Regional Representation for Europe |  | 1 | official_guidance | rr-europe.woah.org |
| WikiVet (Royal Veterinary College and partners) |  | 1 | peer_reviewed | en.wikivet.net |
| Wikidata Query Service | Wikimedia Foundation | 1 | dataset | query.wikidata.org |
| World Health Organization (Global Health Observatory) | World Health Organization | 1 | dataset | www.who.int |
| World Health Organization (WHO) | Organización Mundial de la Salud (OMS) | 1 | official_guidance | www.who.int |
| World Small Animal Veterinary Association (WSAVA), Vaccination Guidelines Group | World Small Animal Veterinary Association, Vaccination Guidelines Group | 1 | peer_reviewed | pmc.ncbi.nlm.nih.gov |
| World Small Animal Veterinary Association, Vaccination Guidelines Group | 世界小動物獣医師会 ワクチネーションガイドライングループ | 1 | guideline | www.wsava.org |

### GB (143 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Dogs Trust |  | 16 | expert_org, peer_reviewed | www.dogstrust.org.uk |
| British Veterinary Association |  | 13 | guideline, expert_org | www.bva.co.uk |
| Department for Environment, Food and Rural Affairs |  | 9 | official_guidance, law | assets.publishing.service.gov.uk, www.gov.uk |
| Royal Society for the Prevention of Cruelty to Animals |  | 9 | expert_org | www.rspca.org.uk |
| The Kennel Club (UK) | The Kennel Club | 9 | dataset | www.royalkennelclub.com, www.thekennelclub.org.uk |
| The Royal Kennel Club |  | 7 | expert_org, guideline | www.royalkennelclub.com |
| People's Dispensary for Sick Animals |  | 6 | dataset, expert_org | www.pdsa.org.uk |
| Dogs Trust (UK charity) | Dogs Trust | 4 | dataset | dogstrust.org.uk, www.dogstrust.org.uk |
| GOV.UK |  | 4 | official_guidance | www.gov.uk |
| Royal Veterinary College, VetCompass Programme | Royal Veterinary College (VetCompass) | 4 | dataset, expert_org | www.rvc.ac.uk |
| UK Pet Food |  | 4 | industry | www.ukpetfood.org |
| University of Liverpool, Small Animal Veterinary Surveillance Network | University of Liverpool (SAVSNET) | 4 | dataset | www.liverpool.ac.uk |
| legislation.gov.uk (The National Archives) | legislation.gov.uk | 4 | law | www.legislation.gov.uk |
| Animal Behaviour and Training Council |  | 3 | guideline, expert_org | abtc.org.uk |
| British Veterinary Association and The Royal Kennel Club |  | 3 | expert_org | www.bva.co.uk |
| Defra and Animal and Plant Health Agency | Department for Environment, Food and Rural Affairs and Animal and Plant Health Agency | 2 | official_guidance | www.gov.uk |
| Department for Environment, Food and Rural Affairs (Defra), UK | Department for Environment, Food and Rural Affairs | 2 | official_guidance, dataset | assets.publishing.service.gov.uk |
| Royal College of Veterinary Surgeons |  | 2 | expert_org, guideline | www.rcvs.org.uk |
| Royal Veterinary College |  | 2 | peer_reviewed | www.rvc.ac.uk |
| Veterinary Medicines Directorate |  | 2 | official_guidance | www.gov.uk, www.vmd.defra.gov.uk |
| Welsh Government |  | 2 | law, official_guidance | www.gov.wales |
| Agria Pet Insurance (UK) | Agria Pet Insurance | 1 | industry | agriapet.co.uk |
| Animal and Plant Health Agency |  | 1 | law | www.gov.uk |
| Association of British Insurers |  | 1 | industry | www.abi.org.uk |
| Battersea Dogs and Cats Home |  | 1 | expert_org | www.battersea.org.uk |
| Blue Cross |  | 1 | expert_org | www.bluecross.org.uk |
| British Small Animal Veterinary Association |  | 1 | expert_org | bsavalibrary.com |
| CAB International, VetMed Resource (CAB Abstracts) | CAB International | 1 | industry | www.cabidigitallibrary.org |
| Competition and Markets Authority |  | 1 | official_guidance | www.gov.uk |
| Department of Agriculture, Environment and Rural Affairs (DAERA), Northern Ireland | Department of Agriculture, Environment and Rural Affairs (Northern Ireland) | 1 | dataset | www.daera-ni.gov.uk |
| Department of Agriculture, Environment and Rural Affairs (Northern Ireland) | Department of Agriculture, Environment and Rural Affairs | 1 | law | www.daera-ni.gov.uk |
| Dogs Trust (Generation Pup study) | Dogs Trust | 1 | peer_reviewed | www.dogstrust.org.uk |
| Elanco (licensee of the University of Liverpool) |  | 1 | industry | my.elanco.com |
| Guide Dogs for the Blind Association (Guide Dogs UK) |  | 1 | guideline | www.guidedogs.org.uk |
| NHS England Digital |  | 1 | dataset | digital.nhs.uk |
| NOAH (National Office of Animal Health) |  | 1 | industry | www.noahcompendium.co.uk |
| Office for National Statistics (ONS) | Office for National Statistics | 1 | dataset | www.ons.gov.uk |
| Petlog (managed by The Kennel Club) |  | 1 | industry | www.petlog.org.uk |
| Scottish Government |  | 1 | law | www.gov.scot |
| The Royal Kennel Club (UK) | The Royal Kennel Club | 1 | dataset | www.thekennelclub.org.uk |
| The Royal Kennel Club and University of Cambridge |  | 1 | expert_org | www.royalkennelclub.com |
| UK Health Security Agency |  | 1 | official_guidance | www.gov.uk |
| University of Cambridge Department of Veterinary Medicine |  | 1 | guideline | www.vet.cam.ac.uk |
| University of Cambridge, Department of Veterinary Medicine |  | 1 | peer_reviewed | www.vet.cam.ac.uk |
| University of Edinburgh, Royal (Dick) School of Veterinary Studies (Coursera) |  | 1 | expert_org | www.coursera.org |
| University of Glasgow (licensed to NewMetrica Ltd) |  | 1 | guideline | wsava.org |
| University of Lincoln |  | 1 | peer_reviewed | ipstore.lincoln.ac.uk |
| University of Liverpool |  | 1 | peer_reviewed | www.liverpool.ac.uk |
| University of Liverpool, SAVSNET | University of Liverpool, Small Animal Veterinary Surveillance Network | 1 | dataset | www.liverpool.ac.uk |
| University of Portsmouth, Department of Psychology |  | 1 | peer_reviewed | www.port.ac.uk |
| Visual Geometry Group, University of Oxford, with IIIT Hyderabad | Visual Geometry Group, University of Oxford | 1 | dataset | www.robots.ox.ac.uk |
| WALTHAM Petcare Science Institute |  | 1 | industry | www.waltham.com |
| Zenodo, record deposited by the study authors | Zenodo (CERN) record | 1 | dataset | zenodo.org |

### KR (64 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| National Institute of Animal Science (Rural Development Administration) | 국립축산과학원 | 16 | official_guidance | nias.go.kr |
| Ministry of Agriculture, Food and Rural Affairs | 농림축산식품부 | 13 | official_guidance, law, dataset | community.lawmaking.go.kr, www.law.go.kr, www.mafra.go.kr |
| Animal and Plant Quarantine Agency | 농림축산식품부 농림축산검역본부 | 10 | official_guidance, dataset | www.animal.go.kr, www.apqa.go.kr, www.data.go.kr, www.mafra.go.kr |
| Seoul National University Veterinary Medical Teaching Hospital | 서울대학교 수의과대학 동물병원 | 9 | expert_org | vmth.snu.ac.kr |
| Korean Veterinary Medical Association | 대한수의사회 | 3 | guideline, expert_org | kvma.or.kr, www.kvma.or.kr |
| National Institute of Animal Science, Rural Development Administration | 농촌진흥청 국립축산과학원 | 2 | official_guidance | www.korea.kr, www.rda.go.kr |
| Financial Services Commission | 금융위원회 | 1 | official_guidance | www.fsc.go.kr |
| KB Financial Group Management Research Institute | KB금융지주 KB경영연구소 | 1 | industry | www.kbfg.com |
| Korea Consumer Agency | 한국소비자원 | 1 | official_guidance | www.kca.go.kr |
| Korea Disease Control and Prevention Agency | 질병관리청 | 1 | official_guidance | www.kdca.go.kr |
| Korea Insurance Research Institute | 보험연구원 | 1 | industry | www.kiri.or.kr |
| Ministry of Agriculture, Food and Rural Affairs and Rural Development Administration | 농림축산식품부 · 농촌진흥청 | 1 | official_guidance | www.mafra.go.kr |
| Ministry of Agriculture, Food and Rural Affairs, Animal Protection Division | 농림축산식품부 동물보호과 | 1 | dataset | mafra.go.kr |
| Ministry of Agriculture, Food and Rural Affairs, Animal and Plant Quarantine Agency (Korea) | 농림축산식품부 농림축산검역본부 | 1 | dataset | www.data.go.kr |
| Ministry of Government Legislation | 법제처 | 1 | official_guidance | www.easylaw.go.kr |
| Rural Development Administration | 농촌진흥청 | 1 | official_guidance | www.korea.kr |
| Seoul Metropolitan Government Animal Protection Division | 서울특별시 동물보호과 | 1 | official_guidance | news.seoul.go.kr |

### AU (42 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| RSPCA Australia |  | 19 | expert_org | kb.rspca.org.au |
| Department of Agriculture, Fisheries and Forestry (Australia) | Department of Agriculture, Fisheries and Forestry | 3 | official_guidance | www.agriculture.gov.au |
| Animal Medicines Australia |  | 2 | dataset | animalmedicinesaustralia.org.au |
| Dogs Australia (Australian National Kennel Council) | Dogs Australia | 2 | expert_org | dogsaustralia.org.au |
| Queensland Government |  | 2 | official_guidance | www.qld.gov.au |
| Agriculture Victoria |  | 1 | official_guidance | agriculture.vic.gov.au |
| Agriculture Victoria (Department of Energy, Environment and Climate Action) | Agriculture Victoria | 1 | official_guidance | agriculture.vic.gov.au |
| Australian Pesticides and Veterinary Medicines Authority |  | 1 | dataset | portal.apvma.gov.au |
| Business Queensland |  | 1 | official_guidance | business.qld.gov.au |
| Dogs Victoria |  | 1 | expert_org | dogsvictoria.org.au |
| Government of South Australia, Department for Environment and Water | Government of South Australia | 1 | official_guidance | www.environment.sa.gov.au |
| Government of Western Australia, Department of Local Government, Industry Regulation and Safety | Government of Western Australia | 1 | law | www.wa.gov.au |
| NSW Department of Primary Industries and Regional Development | NSW Department of Primary Industries | 1 | official_guidance | www.dpi.nsw.gov.au |
| NSW Office of Local Government |  | 1 | official_guidance | www.olg.nsw.gov.au |
| Queensland Parliamentary Counsel (legislation.qld.gov.au) | Queensland Parliamentary Counsel | 1 | law | www.legislation.qld.gov.au |
| Sydney School of Veterinary Science, University of Sydney |  | 1 | expert_org | www.sydney.edu.au |
| Tasmanian Government (legislation.tas.gov.au) | Tasmanian Government | 1 | law | www.legislation.tas.gov.au |
| University of Sydney (VetCompass Australia) | University of Sydney | 1 | peer_reviewed | vetcompass.com.au |
| University of Sydney, Sydney School of Veterinary Science (OMIA) | University of Sydney | 1 | dataset | www.omia.org |

### DE (38 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Veterinary Association for Animal Welfare (TVT) | Tierärztliche Vereinigung für Tierschutz e.V. (TVT) | 9 | expert_org | tierschutz-tvt.de |
| German Animal Welfare Federation | Deutscher Tierschutzbund e.V. | 4 | expert_org | www.tierschutzbund.de |
| Berlin Senate Department for Justice and Consumer Protection | Senatsverwaltung für Justiz und Verbraucherschutz Berlin | 3 | dataset | www.berlin.de |
| ESCCAP Germany | ESCCAP Deutschland | 3 | guideline | www.esccap.de |
| Hamburg Authority for Justice and Consumer Protection | Behörde für Justiz und Verbraucherschutz, Freie und Hansestadt Hamburg | 3 | dataset, official_guidance | dokumente.hamburg.de, www.hamburg.de |
| Bavarian State Office for Health and Food Safety (LGL) | Bayerisches Landesamt für Gesundheit und Lebensmittelsicherheit (LGL) | 2 | official_guidance | www.lgl.bayern.de |
| Federal Ministry of Justice (publisher) / Federal Ministry of Food and Agriculture | Bundesministerium der Justiz / BMEL | 2 | law | www.gesetze-im-internet.de |
| German Federal Veterinary Chamber (BTK) | Bundestierärztekammer e.V. | 2 | guideline | www.bundestieraerztekammer.de |
| German Pet Trade Association (ZZF) and German Pet Care Industry Association (IVH) | Zentralverband Zoologischer Fachbetriebe Deutschlands (ZZF) und Industrieverband Heimtierbedarf (IVH) | 2 | industry | www.zzf.de |
| North Rhine-Westphalia Ministry of Agriculture and Consumer Protection | Ministerium für Landwirtschaft und Verbraucherschutz Nordrhein-Westfalen | 2 | dataset | www.mlv.nrw.de |
| Standing Committee on Veterinary Vaccination (StIKo Vet) at the Friedrich-Loeffler-Institut | Ständige Impfkommission Veterinärmedizin (StIKo Vet) am Friedrich-Loeffler-Institut | 2 | guideline | stiko-vet.fli.de, www.openagrar.de |
| Berlin House of Representatives (Senate answer to written question 19/17424) | Abgeordnetenhaus von Berlin | 1 | official_guidance | pardok.parlament-berlin.de |
| Breeding-Defect Evidence Network (QUEN) | Qualzucht-Evidenz-Netzwerk (QUEN) gGmbH | 1 | expert_org | qualzucht-datenbank.eu |
| Free and Hanseatic City of Hamburg, Senate Chancellery | Freie und Hansestadt Hamburg, Senatskanzlei | 1 | official_guidance | www.hamburg.de |
| Max Planck Institute for Intelligent Systems |  | 1 | dataset | barc.is.tue.mpg.de |

### CA (37 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Canadian Veterinary Medical Association (CVMA) | Association canadienne des médecins vétérinaires | 21 | guideline, law | www.canadianveterinarians.net |
| Canadian Food Inspection Agency (CFIA) | Agence canadienne d'inspection des aliments | 3 | official_guidance, law | inspection.canada.ca |
| The City of Calgary | City of Calgary | 3 | dataset | data.calgary.ca |
| Canadian Parasitology Expert Panel (CPEP) | Canadian Parasitology Expert Panel | 2 | guideline | research-groups.usask.ca |
| Government of Quebec (Légis Québec) | Gouvernement du Québec | 2 | law | www.legisquebec.gouv.qc.ca |
| University of Guelph, Ontario Veterinary College |  | 2 | expert_org | books.lib.uoguelph.ca |
| Alberta King's Printer (Province of Alberta) | Alberta King's Printer | 1 | law | kings-printer.alberta.ca |
| BC Laws (King's Printer, British Columbia) | BC Laws, King's Printer | 1 | law | www.bclaws.gov.bc.ca |
| City of Edmonton |  | 1 | dataset | data.edmonton.ca |
| Health Canada |  | 1 | dataset | health-products.canada.ca |

### ES (34 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| ESCCAP Spain (European Scientific Counsel Companion Animal Parasites) | ESCCAP España (Consejo Europeo para el Control de las Parasitosis en los animales de compañía) | 5 | guideline | www.esccap.es |
| Spanish Agency of Medicines (AEMPS) and Ministry of Agriculture (MAPA), National Antibiotic Resistance Plan (PRAN) | Agencia Española de Medicamentos y Productos Sanitarios (AEMPS) y Ministerio de Agricultura, Pesca y Alimentación (MAPA), Plan Nacional frente a la Resistencia a los Antibióticos (PRAN) | 4 | guideline | resistenciaantibioticos.es |
| General Council of Veterinary Colleges of Spain | Consejo General de Colegios Veterinarios de España (Organización Colegial Veterinaria) | 3 | expert_org | www.colvet.es |
| Spanish Official State Gazette (BOE) | Agencia Estatal Boletín Oficial del Estado | 3 | law | www.boe.es |
| Barcelona City Council | Ajuntament de Barcelona | 2 | dataset | datos.gob.es, opendata-ajuntament.barcelona.cat |
| Spanish Ministry of Agriculture, Fisheries and Food | Ministerio de Agricultura, Pesca y Alimentación | 2 | official_guidance | www.mapa.gob.es |
| Spanish Ministry of Social Rights, Consumer Affairs and the 2030 Agenda | Ministerio de Derechos Sociales, Consumo y Agenda 2030 | 2 | official_guidance, law | www.dsca.gob.es |
| Affinity Foundation (Spain) | Fundación Affinity | 1 | dataset | www.fundacion-affinity.org |
| Basque Government, Open Data Euskadi | Gobierno Vasco, Open Data Euskadi | 1 | dataset | datos.gob.es |
| Gijón City Council | Ayuntamiento de Gijón | 1 | dataset | datos.gob.es |
| Government of Aragon | Gobierno de Aragón | 1 | dataset | opendata.aragon.es |
| Madrid City Council | Ayuntamiento de Madrid | 1 | dataset | datos.madrid.es |
| Regional Government of Andalusia | Junta de Andalucía | 1 | dataset | datos.gob.es |
| Royal Canine Society of Spain | Real Sociedad Canina de España | 1 | expert_org | www.rsce.es |
| Spanish Agency of Medicines and Medical Devices (AEMPS) | Agencia Española de Medicamentos y Productos Sanitarios (AEMPS) | 1 | dataset | cimavet.aemps.es |
| Spanish Agency of Medicines and Medical Devices (AEMPS), National Antibiotic Resistance Plan | Agencia Española de Medicamentos y Productos Sanitarios (AEMPS), Plan Nacional de Resistencia a los Antibióticos | 1 | guideline | resistenciaantibioticos.es |
| Spanish Agency of Medicines and Medical Devices (AEMPS), National Antibiotic Resistance Plan (PRAN) | Agencia Española de Medicamentos y Productos Sanitarios (AEMPS), Plan Nacional frente a la Resistencia a los Antibióticos (PRAN) | 1 | guideline | resistenciaantibioticos.es |
| Spanish Association of Pet Food Manufacturers (ANFAAC) | Asociación Nacional de Fabricantes de Alimentos para Animales de Compañía (ANFAAC) | 1 | industry | www.anfaac.org |
| Spanish Ministry of Social Rights, Consumer Affairs and 2030 Agenda, Directorate General for Animal Rights | Ministerio de Derechos Sociales, Consumo y Agenda 2030, Dirección General de Derechos de los Animales | 1 | official_guidance | www.dsca.gob.es |
| Terrassa City Council | Ayuntamiento de Terrassa | 1 | dataset | datos.gob.es |

### IT (31 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Experimental Zooprophylactic Institute of the Venetian Regions (IZSVe) | Istituto Zooprofilattico Sperimentale delle Venezie (IZSVe) | 10 | guideline, official_guidance | www.izsvenezie.it |
| Italian Ministry of Health | Ministero della Salute | 3 | official_guidance, dataset | www.salute.gov.it |
| Italian Official Gazette, Normattiva portal | Gazzetta Ufficiale, portale Normattiva | 3 | law | www.normattiva.it |
| Veneto Region | Regione Veneto | 3 | dataset | www.dati.gov.it |
| Italian Association of Pet Food and Pet Care Companies (ASSALCO) | ASSALCO | 2 | industry | www.assalco.it |
| Zenodo, record deposited by the study authors | Zenodo (CERN) record | 2 | dataset | zenodo.org |
| Assalco, Italian association of pet food and care companies | Assalco, Associazione nazionale imprese alimentazione e cura degli animali da compagnia | 1 | industry | business.gov.lv |
| Istat, Italian National Institute of Statistics | Istituto nazionale di statistica (Istat) | 1 | dataset | www.istat.it |
| Italian Ministry of Health (Official Gazette) | Ministero della Salute (Gazzetta Ufficiale) | 1 | law | www.gazzettaufficiale.it |
| Italian Society of Companion Animal Veterinarians (SCIVAC) | SCIVAC, Società Culturale Italiana Veterinari per Animali da Compagnia | 1 | guideline | www.scivac.it |
| Legambiente |  | 1 | expert_org | www.legambiente.it |
| Municipality of Lecce, animal protection office | Comune di Lecce, Ufficio Tutela degli Animali | 1 | dataset | www.dati.gov.it |
| National Federation of Italian Veterinary Orders (FNOVI) | Federazione Nazionale Ordini Veterinari Italiani (FNOVI) | 1 | guideline | www.fnovi.it |
| SWG poll for Assalco, Italian pet food and care association | SWG S.p.A., per Assalco | 1 | industry | www.agcom.it |

### FR (29 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| French Ministry of Agriculture | Ministère de l'Agriculture et de la Souveraineté alimentaire | 13 | dataset, official_guidance, law | agriculture.gouv.fr, www.data.gouv.fr |
| ESCCAP France |  | 4 | expert_org | www.esccap.fr |
| National I-CAD identification file (Ingenium animalis) | Fichier National I-CAD (Ingenium animalis) | 3 | dataset, official_guidance | www.fondationbrigittebardot.fr |
| FACCO, French pet food manufacturers federation | FACCO, Fédération des fabricants d'aliments pour chiens, chats, oiseaux et autres animaux familiers | 2 | industry | www.facco.fr |
| I-CAD, French national identification register for pet carnivores | I-CAD, Fichier national d'identification des carnivores domestiques | 2 | dataset, official_guidance | www.i-cad.fr |
| City of Grenoble | Ville de Grenoble | 1 | dataset | www.data.gouv.fr |
| French Agency for Food, Environmental and Occupational Health and Safety (Anses) | Agence nationale de sécurité sanitaire de l'alimentation, de l'environnement et du travail (Anses) | 1 | dataset | www.anses.fr |
| National Veterinary School of Toulouse (ENVT) | École nationale vétérinaire de Toulouse (ENVT) | 1 | expert_org | vegetox.envt.fr |
| VetAgro Sup, National Veterinary Toxicology Information Centre (CNITV) | VetAgro Sup, Centre National d'Informations Toxicologiques Vétérinaires (CNITV) | 1 | expert_org | www.vetagro-sup.fr |
| data.gouv.fr (publisher not named in the record) |  | 1 | dataset | www.data.gouv.fr |

### HK (29 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Agriculture, Fisheries and Conservation Department, Hong Kong | 漁農自然護理署 | 14 | official_guidance, law | www.afcd.gov.hk, www.pets.gov.hk |
| Society for the Prevention of Cruelty to Animals (Hong Kong) | 香港愛護動物協會 | 5 | expert_org | petloss.spca.org.hk, www.spca.org.hk |
| Department of Justice, Hong Kong e-Legislation | 律政司 雙語法例資料庫 | 4 | law | www.elegislation.gov.hk |
| Government of the Hong Kong SAR | 香港特別行政區政府 | 4 | official_guidance | www.healthbureau.gov.hk, www.info.gov.hk |
| City University of Hong Kong Animal Welfare Series / Veterinary Specialty Hospital Hong Kong | 香港城市大學 / 獸醫專科醫院 | 1 | expert_org | www.cityu.edu.hk |
| Hong Kong Veterinary Association | 香港獸醫學會 | 1 | guideline | www.afcd.gov.hk |

### NL (26 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Dutch National Information Centre for Companion Animals (LICG) | Landelijk InformatieCentrum Gezelschapsdieren (LICG) | 17 | expert_org | media.umbraco.io, professionals.licg.nl, www.licg.nl |
| Netherlands Enterprise Agency (RVO) | Rijksdienst voor Ondernemend Nederland (RVO) | 4 | official_guidance | www.rvo.nl |
| Raad van Beheer (Dutch Kennel Club) | Raad van Beheer op Kynologisch Gebied in Nederland | 2 | expert_org | houdenvanhonden.nl, www.houdenvanhonden.nl |
| Dutch Government Legislation Database | Wettenbank, Overheid.nl | 1 | law | wetten.overheid.nl |
| Government of the Netherlands (Ministry of Agriculture, Fisheries, Food Security and Nature) | Rijksoverheid (Ministerie van LVVN) | 1 | official_guidance | www.rijksoverheid.nl |
| Statistics Netherlands (CBS) | Centraal Bureau voor de Statistiek | 1 | dataset | www.cbs.nl |

### BR (23 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Brazilian Federal Council of Veterinary Medicine (CFMV) | Conselho Federal de Medicina Veterinária (CFMV) | 5 | law, guideline | manual.cfmv.gov.br, www.unip.br |
| Brazilian Ministry of Health | Ministério da Saúde | 2 | official_guidance | www.gov.br |
| Belo Horizonte City Health Secretariat | Prefeitura de Belo Horizonte, Secretaria Municipal de Saúde | 1 | official_guidance | prefeitura.pbh.gov.br |
| Brazilian Federal Council of Veterinary Medicine | Conselho Federal de Medicina Veterinária (CFMV) | 1 | guideline | www.cfmv.gov.br |
| Brazilian Institute of Geography and Statistics (IBGE) | Instituto Brasileiro de Geografia e Estatística (IBGE) | 1 | dataset | biblioteca.ibge.gov.br |
| Brazilian Ministries of Health and of Agriculture | Ministério da Saúde e Ministério da Agricultura, Pecuária e Abastecimento | 1 | law | bvsms.saude.gov.br |
| Brazilian Ministry of Agriculture and Livestock (MAPA) | Ministério da Agricultura, Pecuária e Abastecimento (MAPA) | 1 | law | www.gov.br |
| Brazilian Ministry of Agriculture and Livestock (Vigiagro) | Ministério da Agricultura e Pecuária (Vigiagro) | 1 | official_guidance | www.gov.br |
| Brazilian Ministry of Agriculture and Livestock, Agricultural Defense Secretariat | Ministério da Agricultura e Pecuária, Secretaria de Defesa Agropecuária | 1 | official_guidance | www.gov.br |
| Brazilian Ministry of Health, Secretariat of Health and Environment Surveillance | Ministério da Saúde, Secretaria de Vigilância em Saúde e Ambiente | 1 | official_guidance | www.gov.br |
| City of Belo Horizonte Municipal Environment Secretariat | Prefeitura de Belo Horizonte, Secretaria Municipal de Meio Ambiente | 1 | official_guidance | prefeitura.pbh.gov.br |
| City of São Paulo Municipal Health Secretariat | Prefeitura de São Paulo, Secretaria Municipal da Saúde | 1 | official_guidance | prefeitura.sp.gov.br |
| City of São Paulo Municipal Health Secretariat, Zoonoses Surveillance Division | Prefeitura de São Paulo, Secretaria Municipal da Saúde (Divisão de Vigilância de Zoonoses) | 1 | official_guidance | drive.prefeitura.sp.gov.br |
| Federal University of Alfenas | Universidade Federal de Alfenas (UNIFAL-MG) | 1 | expert_org | www.unifal-mg.edu.br |
| Pasteur Institute, São Paulo State Health Secretariat | Instituto Pasteur, Secretaria de Estado da Saúde de São Paulo | 1 | official_guidance | www.saude.sp.gov.br |
| Presidency of the Republic of Brazil | Presidência da República, Palácio do Planalto | 1 | law | planalto.gov.br |
| São Paulo City Council | Câmara Municipal de São Paulo | 1 | law | www.saopaulo.sp.leg.br |
| University of Brasília Health Situation Room | Universidade de Brasília, Sala de Situação de Saúde | 1 | expert_org | sds.unb.br |

### SE (23 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Swedish Board of Agriculture (Jordbruksverket) | Jordbruksverket | 6 | dataset, official_guidance | jordbruksverket.se, www.mynewsdesk.com |
| Swedish Kennel Club (SKK) | Svenska Kennelklubben | 5 | expert_org, dataset | hundar.skk.se, skk.se, via.tt.se, www.skk.se |
| National Veterinary Institute, Sweden (SVA) | Statens veterinärmedicinska anstalt (SVA) | 3 | official_guidance | www.sva.se |
| Agria Animal Insurance | Agria Djurförsäkring | 2 | industry | www.agria.se |
| Swedish Board of Agriculture | Jordbruksverket | 2 | official_guidance | jordbruksverket.se |
| Sveland Animal Insurance (Sweden) | Sveland Djurförsäkringar | 1 | industry | sveland.se |
| Swedish Competition Authority | Konkurrensverket | 1 | official_guidance | www.konkurrensverket.se |
| Swedish Kennel Club (SKK) / Swedish Sennenhund Club | Svenska Kennelklubben (SKK) / Svenska Sennenhundklubben | 1 | expert_org | www.skk.se |
| Swedish Working Dog Club (SBK) | Svenska Brukshundklubben | 1 | dataset | brukshundklubben.se |
| Zenodo, record deposited by the study authors | Zenodo (CERN) record | 1 | dataset | zenodo.org |

### BE (21 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Flemish Government, Animal Welfare Flanders | Vlaanderen.be, Departement Omgeving, Dierenwelzijn Vlaanderen | 9 | official_guidance, dataset | www.vlaanderen.be |
| Brussels Environment (Brussels-Capital Region) | Bruxelles Environnement | 3 | official_guidance | document.environnement.brussels, environnement.brussels |
| Public Service of Wallonia | Service public de Wallonie | 3 | official_guidance, law | wallonie.be, www.wallonie.be |
| City of Brussels | Ville de Bruxelles | 2 | official_guidance | www.brussels.be |
| Brussels Animal Welfare Council, Brussels Environment | Conseil bruxellois du bien-être animal, Bruxelles Environnement | 1 | official_guidance | environnement.brussels |
| Government of Wallonia | Gouvernement wallon | 1 | law | wallex.wallonie.be |
| Municipality of Saint-Josse-ten-Noode (Brussels) | Commune de Saint-Josse-ten-Noode | 1 | official_guidance | www.sjtn.brussels |
| Zenodo, record deposited by the study authors | Zenodo (CERN) record | 1 | dataset | zenodo.org |

### NO (21 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Norwegian Food Safety Authority | Mattilsynet | 15 | official_guidance, law | www.mattilsynet.no |
| Norwegian Kennel Club (NKK) | Norsk Kennel Klub | 6 | dataset | dogweb.nkk.no, nkk-hunnesweb.files.svdcdn.com, www.nkk.no |

### SG (21 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| National Parks Board (NParks), Animal & Veterinary Service (AVS) | National Parks Board, Animal & Veterinary Service | 15 | official_guidance, law | avs.nparks.gov.sg, isomer-user-content.by.gov.sg |
| Singapore Veterinary Association |  | 3 | expert_org | sva.org.sg |
| Attorney-General's Chambers, Singapore (Singapore Statutes Online) | Attorney-General's Chambers, Singapore | 1 | law | sso.agc.gov.sg |
| Housing & Development Board, Singapore | Housing & Development Board | 1 | official_guidance | www.hdb.gov.sg |
| National Parks Board (NParks) Animal & Veterinary Service and Singapore Veterinary Association | National Parks Board, Animal & Veterinary Service; Singapore Veterinary Association | 1 | guideline | isomer-user-content.by.gov.sg |

### CH (20 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Swiss Federal Food Safety and Veterinary Office (FSVO) | Bundesamt für Lebensmittelsicherheit und Veterinärwesen (BLV) | 7 | official_guidance | www.blv.admin.ch |
| Identitas AG (Swiss animal traceability operator) | Identitas AG | 3 | dataset | ckan.opendata.swiss |
| City of Zurich, Municipal Police Dog Control | Stadtpolizei Zürich, Hundekontrolle | 2 | dataset | data.stadt-zuerich.ch |
| Swiss Association for Small Animal Medicine (SVK-ASMPA) | Schweizerische Vereinigung für Kleintiermedizin (SVK-ASMPA) | 2 | guideline | svk-asmpa.ch |
| Zenodo, record deposited by the study authors | Zenodo (CERN) record | 2 | dataset | zenodo.org |
| ESCCAP Switzerland | ESCCAP Schweiz | 1 | guideline | www.esccap.ch |
| Identitas AG for the Swiss FSVO | Identitas AG / BLV | 1 | official_guidance | www.amicus.ch |
| Swiss Confederation (Fedlex) | Schweizerische Eidgenossenschaft (Fedlex) | 1 | law | www.fedlex.admin.ch |
| University of Zurich (Gianluca Boo), hosted on Zenodo |  | 1 | dataset | zenodo.org |

### PT (20 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Portuguese Directorate-General for Food and Veterinary Affairs (DGAV) | Direção-Geral de Alimentação e Veterinária (DGAV) | 17 | official_guidance, law | www.dgav.pt |
| Portuguese Companion Animal Information System (SIAC) | Sistema de Informação de Animais de Companhia (SIAC) | 2 | law, official_guidance | siac.pt |
| Portuguese Institute for Nature Conservation and Forests, companion animal welfare department | Instituto da Conservação da Natureza e das Florestas, Departamento de Bem-Estar dos Animais de Companhia | 1 | dataset | www.icnf.pt |

### IE (19 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Department of Agriculture, Food and the Marine (Ireland) | Department of Agriculture, Food and the Marine | 7 | official_guidance, dataset | assets.gov.ie, www.gov.ie |
| Dogs Trust Ireland |  | 4 | dataset, expert_org | www.dogstrust.ie |
| Department of Rural and Community Development (Ireland) | Department of Rural and Community Development | 2 | dataset | assets.gov.ie, datacatalogue.gov.ie |
| Irish Statute Book |  | 2 | law | www.irishstatutebook.ie |
| Dogs Trust Ireland, Lead and Learn Academy |  | 1 | expert_org | www.dogstrust.ie |
| Houses of the Oireachtas (Irish Statute Book) | Houses of the Oireachtas | 1 | law | www.irishstatutebook.ie |
| Office of the Attorney General (Irish Statute Book) | Oifig an Ard-Aighne (Office of the Attorney General) | 1 | law | www.irishstatutebook.ie |
| Veterinary Council of Ireland |  | 1 | official_guidance | cms.vci.ie |

### PL (18 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Polish Small Animal Veterinary Association (PSLWMZ) | Polskie Stowarzyszenie Lekarzy Weterynarii Małych Zwierząt | 7 | guideline | www.pslwmz.pl |
| Chief Veterinary Inspectorate | Główny Inspektorat Weterynarii | 3 | official_guidance | www.wetgiw.gov.pl |
| Marshal of the Sejm of the Republic of Poland | Marszałek Sejmu Rzeczypospolitej Polskiej | 2 | law | eli.gov.pl |
| Chief Veterinary Officer of Poland | Główny Lekarz Weterynarii | 1 | official_guidance | www.wetgiw.gov.pl |
| Deputy Chief Veterinary Officer | Zastępca Głównego Lekarza Weterynarii | 1 | official_guidance | bip.brpo.gov.pl |
| Polish Kennel Club (ZKwP) | Związek Kynologiczny w Polsce | 1 | dataset | zkwp.pl |
| Polish Pet Food Producers Association (POLKARMA), hosted by PSLWMZ | Polskie Stowarzyszenie Producentów Karmy dla Zwierząt Domowych (POLKARMA), na stronie PSLWMZ | 1 | industry | www.pslwmz.pl |
| Prime Minister of Poland, to the Sejm | Prezes Rady Ministrów, Sejm Rzeczypospolitej Polskiej | 1 | official_guidance | api.sejm.gov.pl |
| Sejm of the Republic of Poland (Journal of Laws) | Sejm Rzeczypospolitej Polskiej (Dziennik Ustaw) | 1 | law | eli.gov.pl |

### CN (17 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Agriculture and Rural Affairs, China | 中华人民共和国农业农村部 | 3 | law, official_guidance | faolex.fao.org, www.gov.cn |
| Beijing Municipal People's Government | 北京市人民政府 | 1 | law | www.beijing.gov.cn |
| Chinese Center for Disease Control and Prevention | 中国疾病预防控制中心 | 1 | guideline | html.rhhz.net |
| Dog10K consortium | Dog10K Consortium | 1 | dataset | dog10k.org |
| General Administration of Customs, China | 中华人民共和国海关总署 | 1 | law | faolex.fao.org |
| General Office, Ministry of Agriculture and Rural Affairs, China | 农业农村部办公厅 | 1 | official_guidance | www.gov.cn |
| Ministry of Agriculture, China | 农业部 | 1 | official_guidance | rr-asia.woah.org |
| National Disease Control and Prevention Administration and National Health Commission, China | 国家疾病预防控制局; 国家卫生健康委员会 | 1 | official_guidance | www.ndcpa.gov.cn |
| National Genomics Data Center, China (iDog) | 国家基因组科学数据中心 | 1 | dataset | ngdc.cncb.ac.cn |
| Shenzhen Urban Management and Comprehensive Law Enforcement Bureau | 深圳市城市管理和综合执法局 | 1 | law | www.sz.gov.cn |
| Standing Committee of the Beijing Municipal People's Congress | 北京市人民代表大会常务委员会 | 1 | law | www.beijing.gov.cn |
| Standing Committee of the National People's Congress, China | 全国人民代表大会常务委员会 | 1 | law | www.xinhuanet.com |
| Standing Committee of the Shanghai Municipal People's Congress | 上海市人民代表大会常务委员会 | 1 | law | cgzf.sh.gov.cn |
| Teaching Animal Hospital, Nanjing Agricultural University | 南京农业大学教学动物医院 | 1 | expert_org | dwyy.njau.edu.cn |
| Tsinghua University, Department of Computer Science | Tsinghua University | 1 | dataset | cg.cs.tsinghua.edu.cn |

### TW (16 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Justice, Laws and Regulations Database of the Republic of China (Taiwan) | 法務部 全國法規資料庫 | 5 | law | law.moj.gov.tw |
| Ministry of Agriculture, Taiwan | 農業部 | 3 | official_guidance, law | law.moa.gov.tw, www.moa.gov.tw |
| Ministry of Agriculture (Taiwan) | 農業部 | 2 | official_guidance | animal.moa.gov.tw, www.moa.gov.tw |
| Taipei City Animal Protection Office | 臺北市動物保護處 | 2 | official_guidance | www.tcapo.gov.taipei |
| Animal Protection Information Network, Ministry of Agriculture, Taiwan | 農業部 動物保護資訊網 | 1 | official_guidance | animal.moa.gov.tw |
| Animal and Plant Health Inspection Agency, Ministry of Agriculture, Taiwan | 農業部動植物防疫檢疫署 | 1 | official_guidance | pet-epermit.aphia.gov.tw |
| National Taiwan University Veterinary Hospital | 國立臺灣大學生農學院附設動物醫院 | 1 | expert_org | www.vh.ntu.edu.tw |
| Taipei City Government | 臺北市政府 | 1 | law | laws.gov.taipei |

### DK (15 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Danish Veterinary and Food Administration | Fødevarestyrelsen | 6 | official_guidance | www.foedevarestyrelsen.dk |
| Danish Kennel Club (DKK) | Dansk Kennel Klub (DKK) | 3 | expert_org | www.dkk.dk |
| Danish Kennel Club | Dansk Kennel Klub | 2 | dataset, expert_org | dkk.dk, hundeweb.dk |
| Danish Animal Welfare Society | Dyrenes Beskyttelse | 1 | expert_org | www.dyrenesbeskyttelse.dk |
| Danish Society for Small Animal Parasitology (ESCCAP Denmark) | Dansk Selskab for Smådyrsparasitologi (ESCCAP-DK) | 1 | guideline | www.esccap.org |
| University of Copenhagen |  | 1 | dataset | zenodo.org |
| University of Copenhagen, Department of Food and Resource Economics | Københavns Universitet, Institut for Fødevare- og Ressourceøkonomi | 1 | expert_org | foedevarestyrelsen.dk |

### NZ (15 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry for Primary Industries (New Zealand) | Ministry for Primary Industries | 4 | law, official_guidance | www.mpi.govt.nz |
| New Zealand Veterinary Association |  | 4 | guideline | nzva.org.nz |
| SPCA New Zealand |  | 4 | expert_org | www.spca.nz |
| New Zealand Parliamentary Counsel Office |  | 2 | law | legislation.govt.nz, www.legislation.govt.nz |
| Companion Animals New Zealand |  | 1 | dataset | static1.squarespace.com |

### FI (14 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Finnish Kennel Club | Suomen Kennelliitto | 6 | dataset, expert_org | jalostus.kennelliitto.fi, www.kennelliitto.fi |
| Finnish Food Authority | Ruokavirasto | 4 | official_guidance | www.ruokavirasto.fi |
| Finnish Food Authority (Ruokavirasto) | Ruokavirasto | 1 | official_guidance | www.ruokavirasto.fi |
| Statistics Finland | Tilastokeskus | 1 | official_guidance | www.stat.fi |
| University of Helsinki, DogRisk research group | Helsingin yliopisto, DogRisk-tutkimusryhmä | 1 | expert_org | www.helsinki.fi |
| University of Helsinki, Faculty of Veterinary Medicine |  | 1 | expert_org | dspace.uevora.pt |

### IN (12 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Animal Welfare Board of India | भारतीय जीव जंतु कल्याण बोर्ड (Animal Welfare Board of India) | 5 | official_guidance, law | awbi.gov.in |
| National Centre for Disease Control, Ministry of Health and Family Welfare, India | राष्ट्रीय रोग नियंत्रण केंद्र (National Centre for Disease Control) | 2 | official_guidance | rabiesfreeindia.mohfw.gov.in |
| Animal Quarantine and Certification Services, Department of Animal Husbandry and Dairying, India | पशु संगरोध एवं प्रमाणन सेवा (Animal Quarantine and Certification Services) | 1 | law | aqcsindia.gov.in |
| Bureau of Indian Standards | भारतीय मानक ब्यूरो (Bureau of Indian Standards) | 1 | law | www.services.bis.gov.in |
| Ministry of Environment, Forest and Climate Change, Government of India | पर्यावरण, वन और जलवायु परिवर्तन मंत्रालय (Ministry of Environment, Forest and Climate Change) | 1 | law | awbi.gov.in |
| Ministry of Environment, Forest and Climate Change, India | पर्यावरण, वन और जलवायु परिवर्तन मंत्रालय | 1 | law | awbi.gov.in |
| Ministry of Fisheries, Animal Husbandry and Dairying (Department of Animal Husbandry and Dairying), India | मत्स्यपालन, पशुपालन और डेयरी मंत्रालय (पशुपालन एवं डेयरी विभाग) | 1 | law | awbi.gov.in |

### ZA (11 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| South African Veterinary Association |  | 5 | expert_org, guideline | www.sava.co.za |
| Kennel Union of Southern Africa |  | 1 | expert_org | www.kusa.co.za |
| National Institute for Communicable Diseases (South Africa) | National Institute for Communicable Diseases | 1 | official_guidance | www.nicd.ac.za |
| South African Veterinary Association and Kennel Union of Southern Africa |  | 1 | expert_org | www.sava.co.za |
| South African Veterinary Council |  | 1 | guideline | savc.org.za |
| University of Pretoria Faculty of Veterinary Science (Onderstepoort) |  | 1 | expert_org | www.up.ac.za |
| Zenodo, record deposited by the study authors | Zenodo (CERN) record | 1 | dataset | zenodo.org |

### CL (10 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Chilean Agricultural and Livestock Service (SAG) | Servicio Agrícola y Ganadero | 3 | law | sag.cl, www.leychile.cl, www.sag.gob.cl |
| Library of the Chilean National Congress (LeyChile) | Biblioteca del Congreso Nacional de Chile (Ley Chile) | 3 | law | www.leychile.cl |
| Chilean Agriculture and Livestock Service (SAG) | Servicio Agrícola y Ganadero (SAG) | 2 | official_guidance | www.sag.gob.cl |
| ChileAtiende (Government of Chile) | ChileAtiende (Gobierno de Chile) | 1 | official_guidance | www.chileatiende.gob.cl |
| ChileAtiende, Undersecretariat of Regional and Administrative Development | ChileAtiende, Subsecretaría de Desarrollo Regional y Administrativo (SUBDERE) | 1 | official_guidance | www.chileatiende.gob.cl |

### EU (10 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| European Commission |  | 2 | official_guidance | ec.europa.eu, food.ec.europa.eu |
| European Centre for Disease Prevention and Control (ECDC) | European Centre for Disease Prevention and Control | 1 | official_guidance | www.ecdc.europa.eu |
| European Commission, DG Health and Food Safety |  | 1 | official_guidance | gov.si |
| European Commission, transmitted to the Council | European Commission, via Council of the European Union | 1 | official_guidance | data.consilium.europa.eu |
| European Food Safety Authority (EFSA) | European Food Safety Authority | 1 | official_guidance | www.efsa.europa.eu |
| European Food Safety Authority and European Centre for Disease Prevention and Control |  | 1 | official_guidance | www.ecdc.europa.eu |
| European Medicines Agency |  | 1 | official_guidance | medicines.health.europa.eu |
| European Medicines Agency, Union Product Database (veterinary) | European Medicines Agency / national authorities | 1 | dataset | medicines.health.europa.eu |
| Eurostat |  | 1 | dataset | ec.europa.eu |

### AR (9 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Argentine National Agrifood Health and Quality Service (SENASA) | Servicio Nacional de Sanidad y Calidad Agroalimentaria (SENASA) | 4 | official_guidance | www.argentina.gob.ar |
| Argentine National Ministry of Health | Ministerio de Salud de la Nación | 2 | official_guidance, law | www.argentina.gob.ar |
| Statistics and Census Office, City of Buenos Aires | Dirección General de Estadística y Censos, Gobierno de la Ciudad de Buenos Aires | 2 | dataset | www.estadisticaciudad.gob.ar |
| Mendoza Province Ministry of Health, Zoonotic and Vector-borne Diseases Department | Ministerio de Salud, Desarrollo Social y Deportes de Mendoza, Departamento de Enfermedades Zoonóticas y Vectoriales | 1 | official_guidance | www.mendoza.gov.ar |

### AT (9 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| City of Vienna, MA 23 Economy, Labour and Statistics | Stadt Wien, Magistratsabteilung 23 Wirtschaft, Arbeit und Statistik | 3 | dataset | www.wien.gv.at |
| Austrian Federal Chancellery, Legal Information System | Bundeskanzleramt, Rechtsinformationssystem (RIS) | 2 | law | www.ris.bka.gv.at |
| Austrian Competence Centre for Animal-Friendly Husbandry and Animal Welfare (FTT) | Fachstelle für tiergerechte Tierhaltung und Tierschutz (FTT) | 1 | official_guidance | www.salzburg.gv.at |
| Lower Austria provincial government, animal welfare enforcement advisory board | Amt der NÖ Landesregierung (Vollzugsbeirat Tierschutz) | 1 | official_guidance | noe.gv.at |
| University of Veterinary Medicine Vienna | Veterinärmedizinische Universität Wien | 1 | expert_org | www.vetmeduni.ac.at |
| University of Veterinary Medicine Vienna, University of Copenhagen, University of Glasgow |  | 1 | dataset | zenodo.org |

### CZ (8 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| State Veterinary Administration | Státní veterinární správa | 3 | official_guidance | svs.gov.cz |
| Parliament of the Czech Republic (Collection of Laws) | Parlament České republiky (Sbírka zákonů) | 2 | law | www.zakonyprolidi.cz |
| Czech Chamber of Veterinary Surgeons | Komora veterinárních lékařů České republiky | 1 | dataset | registrpsu.gov.cz |
| Czech-Moravian Kennel Union (ČMKU) | Českomoravská kynologická unie | 1 | guideline | www.cmku.cz |
| Ministry of Agriculture of the Czech Republic | Ministerstvo zemědělství České republiky | 1 | law | www.zakonyprolidi.cz |

### CO (7 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Colombian Ministry of Health and Social Protection | Ministerio de Salud y Protección Social | 2 | official_guidance | www.minsalud.gov.co |
| Secretariat of the Colombian Senate | Secretaría del Senado de la República de Colombia | 2 | law | www.secretariasenado.gov.co |
| Bogotá Mayor's Office | Alcaldía Mayor de Bogotá | 1 | official_guidance | bogota.gov.co |
| Colombian Agricultural Institute (ICA) | Instituto Colombiano Agropecuario (ICA) | 1 | official_guidance | www.ica.gov.co |
| Congress of Colombia (text published by the Civil Service Administrative Department) | Congreso de Colombia (texto de la Función Pública) | 1 | law | funcionpublica.gov.co |

### HU (7 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Eotvos Lorand University, Department of Ethology | Eotvos Lorand Egyetem, Etologia Tanszek | 1 | peer_reviewed | ethology.elte.hu |
| Eötvös Loránd University, Department of Ethology | Eötvös Loránd Tudományegyetem, Etológia Tanszék | 1 | peer_reviewed | ethology.elte.hu |
| Hungarian Central Statistical Office (HCSO) | Központi Statisztikai Hivatal (KSH) | 1 | dataset | www.ksh.hu |
| Hungarian Government, National Legal Database | Magyar Kormány, Nemzeti Jogszabálytár | 1 | law | njt.jog.gov.hu |
| National Assembly of Hungary (National Legal Database) | Országgyűlés (Nemzeti Jogszabálytár) | 1 | law | njt.jog.gov.hu |
| National Food Chain Safety Office (NÉBIH) | Nemzeti Élelmiszerlánc-biztonsági Hivatal | 1 | official_guidance | portal.nebih.gov.hu |
| Zenodo, record deposited by the study authors | Zenodo (CERN) record | 1 | dataset | zenodo.org |

### MY (7 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Department of Veterinary Services Malaysia | Jabatan Perkhidmatan Veterinar Malaysia | 7 | law, official_guidance | animalpassport.dvs.gov.my, evetpg.penang.gov.my, www.dvs.gov.my |

### MX (6 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Legal Counsel of Mexico City | Consejería Jurídica y de Servicios Legales de la Ciudad de México | 1 | law | data.consejeria.cdmx.gob.mx |
| Mexican Federal Consumer Protection Agency (Consumer Magazine) | Procuraduría Federal del Consumidor (Revista del Consumidor) | 1 | official_guidance | www.gob.mx |
| Mexican Ministry of Agriculture and Rural Development (SAGARPA) | Secretaría de Agricultura, Ganadería, Desarrollo Rural, Pesca y Alimentación | 1 | law | dof.gob.mx |
| Mexican Ministry of Foreign Affairs (Embassy of Mexico in Austria) | Secretaría de Relaciones Exteriores (Embajada de México en Austria) | 1 | official_guidance | embamex.sre.gob.mx |
| Mexican Ministry of Health | Secretaría de Salud | 1 | law | platiica.economia.gob.mx |
| School of Veterinary Medicine and Animal Science, National Autonomous University of Mexico | Facultad de Medicina Veterinaria y Zootecnia, Universidad Nacional Autónoma de México | 1 | expert_org | www.fmvz.unam.mx |

### RO (6 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Government of Romania (copy on the Romanian Veterinary College site) | Guvernul României (copie pe site-ul Colegiului Medicilor Veterinari) | 2 | law | cmvro.ro |
| Local Council of Oradea | Consiliul Local al Municipiului Oradea | 1 | law | oradea.ro |
| National Sanitary Veterinary and Food Safety Authority (ANSVSA) | Autoritatea Națională Sanitară Veterinară și pentru Siguranța Alimentelor | 1 | law | cmvro.ro |
| Parliament of Romania | Parlamentul României | 1 | law | faolex.fao.org |
| Romanian Veterinary College | Colegiul Medicilor Veterinari din România | 1 | guideline | cmvro.ro |

### TH (6 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| National Institute of Animal Health, Department of Livestock Development, Thailand | สถาบันสุขภาพสัตว์แห่งชาติ กรมปศุสัตว์ | 2 | official_guidance | niah.dld.go.th |
| Department of Disease Control, Ministry of Public Health, Thailand | กรมควบคุมโรค กระทรวงสาธารณสุข | 1 | official_guidance | ddc.moph.go.th |
| Department of Livestock Development, Thailand | กรมปศุสัตว์ | 1 | law | image.mfa.go.th |
| Office of Agricultural Affairs, Royal Thai Embassy Washington, D.C. (for the Department of Livestock Development) | สำนักงานที่ปรึกษาการเกษตร สถานเอกอัครราชทูต ณ กรุงวอชิงตัน (กรมปศุสัตว์) | 1 | official_guidance | image.mfa.go.th |
| Royal Gazette, Secretariat of the Cabinet, Thailand | ราชกิจจานุเบกษา สำนักเลขาธิการคณะรัฐมนตรี | 1 | law | media.thaigov.go.th |

### UY (6 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Official Information Centre (IMPO), Uruguay | Centro de Información Oficial (IMPO), Uruguay | 2 | law | www.impo.com.uy |
| Executive Branch of Uruguay (official legal information centre IMPO) | Poder Ejecutivo de Uruguay (Centro de Información Oficial IMPO) | 1 | law | impo.com.uy |
| Uruguayan Ministries of Public Health and of Livestock, Agriculture and Fisheries | Ministerio de Salud Pública y Ministerio de Ganadería, Agricultura y Pesca de Uruguay | 1 | official_guidance | www.gub.uy |
| Uruguayan Ministry of Livestock, Agriculture and Fisheries, Livestock Services Directorate | Ministerio de Ganadería, Agricultura y Pesca, Dirección General de los Servicios Ganaderos | 1 | law | www.gub.uy |
| Uruguayan Ministry of Public Health | Ministerio de Salud Pública de Uruguay | 1 | official_guidance | www.gub.uy |

### AE (5 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Climate Change and Environment, United Arab Emirates |  | 2 | official_guidance, law | www.moccae.gov.ae |
| Ministry of Agriculture and Fisheries, United Arab Emirates |  | 1 | law | faolex.fao.org |
| Ministry of Justice, United Arab Emirates |  | 1 | law | assets.u.ae |
| The Official Platform of the UAE Government (u.ae) | بوابة الإمارات الرسمية | 1 | official_guidance | u.ae |

### HR (5 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Agriculture of Croatia | Ministarstvo poljoprivrede Republike Hrvatske | 2 | law | narodne-novine.nn.hr |
| Ministry of Agriculture, Fisheries and Rural Development of Croatia | Ministarstvo poljoprivrede, ribarstva i ruralnog razvoja | 2 | law | narodne-novine.nn.hr |
| Croatian Parliament (Official Gazette) | Hrvatski sabor (Narodne novine) | 1 | law | narodne-novine.nn.hr |

### MA (5 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| National Office for Food Safety (ONSSA) | Office National de Sécurité Sanitaire des Produits Alimentaires | 2 | official_guidance | rr-africa.woah.org |
| Directorate of Local Public Services, General Directorate of Local Authorities, Ministry of the Interior, Morocco | Direction des Services Publics Locaux, Direction Générale des Collectivités Territoriales, Ministère de l'Intérieur, Maroc | 1 | official_guidance | rr-africa.woah.org |
| Ministry of Agriculture and Maritime Fisheries, Morocco (published through ONSSA) | Ministère de l'Agriculture et de la Pêche Maritime (ONSSA) | 1 | law | www.onssa.gov.ma |
| National Office for the Sanitary Safety of Food Products (ONSSA), Morocco | Office National de Sécurité Sanitaire des produits Alimentaires (ONSSA) | 1 | official_guidance | www.onssa.gov.ma |

### PE (5 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Congress of the Republic of Peru | Congreso de la República del Perú | 2 | law | leyes.congreso.gob.pe |
| Peruvian National Agrarian Health Service (SENASA) | Servicio Nacional de Sanidad Agraria del Perú (SENASA) | 2 | official_guidance | cdn.www.gob.pe |
| National University of San Marcos (journal portal) | Universidad Nacional Mayor de San Marcos (portal de revistas de investigación) | 1 | guideline | revistasinvestigacion.unmsm.edu.pe |

### PH (5 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Congress of the Philippines | Kongreso ng Pilipinas | 3 | law | lawphil.net |
| Department of Agriculture Bureau of Animal Industry and Department of Health, Philippines | Department of Agriculture, Bureau of Animal Industry; Department of Health | 1 | official_guidance | rr-asia.woah.org |
| Joint DA, DOH, DepEd and DILG (Philippines) | Bureau of Animal Industry, Department of Health, Department of Education, Department of the Interior and Local Government | 1 | law | dev.lawyerly.ph |

### SK (5 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Agriculture and Rural Development of the Slovak Republic | Ministerstvo pôdohospodárstva a rozvoja vidieka Slovenskej republiky | 1 | official_guidance | www.velkeorviste.sk |
| Ministry of Agriculture and State Veterinary and Food Administration of the Slovak Republic | Ministerstvo pôdohospodárstva a rozvoja vidieka SR, Štátna veterinárna a potravinová správa SR | 1 | official_guidance | www.svps.sk |
| National Council of the Slovak Republic (Slov-Lex) | Národná rada Slovenskej republiky (Slov-Lex) | 1 | law | static.slov-lex.sk |
| State Veterinary and Food Administration of the Slovak Republic | Štátna veterinárna a potravinová správa Slovenskej republiky | 1 | official_guidance | www.svps.sk |
| Technical University in Zvolen | Technická univerzita vo Zvolene | 1 | expert_org | kazmz.tuzvo.sk |

### TR (5 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Agriculture and Forestry of Turkey | Tarım ve Orman Bakanlığı | 2 | law, official_guidance | www.lexpera.com.tr, www.tarimorman.gov.tr |
| Grand National Assembly of Turkey, Legislation Information System | Türkiye Büyük Millet Meclisi, Mevzuat Bilgi Sistemi | 1 | law | www.mevzuat.gov.tr |
| Grand National Assembly of Türkiye | Türkiye Büyük Millet Meclisi | 1 | law | turmob.org.tr |
| Ministry of Food, Agriculture and Livestock of Turkey | Gıda, Tarım ve Hayvancılık Bakanlığı | 1 | law | faolex.fao.org |

### DZ (4 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Animal Health Protection Directorate, Ministry of Agriculture and Rural Development, Algeria | Direction de la protection de la santé animale, Ministère de l'Agriculture et du Développement Rural, Algérie | 1 | official_guidance | rr-africa.woah.org |
| Institut Pasteur d'Algérie, Ministry of Health, Algeria | Institut Pasteur d'Algérie, Ministère de la Santé, Algérie | 1 | official_guidance | rr-africa.woah.org |
| Ministry of Agriculture and Rural Development, Algeria | Ministère de l'Agriculture et du Développement Rural, Algérie | 1 | official_guidance | rr-africa.woah.org |
| Veterinary Services Directorate, Ministry of Agriculture and Rural Development, and Institut Pasteur d'Algérie, Algeria | Direction des Services Vétérinaires, Ministère de l'Agriculture et du Développement Rural; Institut Pasteur d'Algérie | 1 | official_guidance | rr-africa.woah.org |

### EE (4 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Agriculture and Food Board of Estonia | Põllumajandus- ja Toiduamet | 3 | official_guidance | pta.agri.ee |
| Minister of Agriculture of Estonia | Põllumajandusminister | 1 | law | faolex.fao.org |

### ID (4 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Directorate of Animal Health, Ministry of Agriculture, Indonesia | Direktorat Kesehatan Hewan, Kementerian Pertanian | 1 | official_guidance | rr-asia.woah.org |
| Government of Dharmasraya Regency, West Sumatra | Pemerintah Kabupaten Dharmasraya | 1 | law | peraturan.bpk.go.id |
| Ministry of Agriculture of Indonesia | Kementerian Pertanian Republik Indonesia | 1 | law | peraturan.bpk.go.id |
| President of the Republic of Indonesia | Presiden Republik Indonesia | 1 | law | peternakan.kaltimprov.go.id |

### IL (4 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Agriculture and Food Security, Veterinary Services | משרד החקלאות וביטחון המזון, השירותים הווטרינריים | 3 | law, official_guidance | www.gov.il |
| Ministry of Agriculture and Rural Development, Legal Office | משרד החקלאות ופיתוח הכפר, הלשכה המשפטית | 1 | official_guidance | www.gov.il |

### IS (4 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Icelandic Food and Veterinary Authority (MAST) | Matvælastofnun (MAST) | 4 | official_guidance, law | www.mast.is |

### KE (4 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| County Government of Nairobi (via Kenya Law) | County Government of Nairobi (Kenya Law) | 1 | law | new.kenyalaw.org |
| National Council for Law Reporting (Kenya Law) |  | 1 | law | new.kenyalaw.org |
| Republic of Kenya (Animal Diseases Act, Cap. 364, subsidiary legislation) | Republic of Kenya | 1 | law | faolex.fao.org |
| Republic of Kenya, rabies programme (presentation at WOAH rabies meeting, Tunis) | Republic of Kenya, rabies programme (presentation by M. Muturi to the WOAH North Africa rabies meeting) | 1 | official_guidance | rr-africa.woah.org |

### LV (4 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Cabinet of Ministers of Latvia | Latvijas Republikas Ministru kabinets | 3 | law | likumi.lv, www.likumi.lv |
| Food and Veterinary Service of Latvia | Pārtikas un veterinārais dienests | 1 | official_guidance | www.pvd.gov.lv |

### ME (4 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Agriculture and Rural Development of Montenegro | Ministarstvo poljoprivrede i ruralnog razvoja Crne Gore | 1 | law | faolex.fao.org |
| Municipal Assembly of Bar, Montenegro | Skupština opštine Bar | 1 | law | bar.me |
| Municipality of Bar working group on the local dog population control plan | Opština Bar, radna grupa za lokalni plan | 1 | official_guidance | bar.me |
| Parliament of Montenegro | Skupština Crne Gore | 1 | law | faolex.fao.org |

### SI (4 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Food Safety, Veterinary and Plant Protection Administration of Slovenia | Uprava za varno hrano, veterinarstvo in varstvo rastlin | 3 | official_guidance | www.gov.si |
| Legal-Information System of the Republic of Slovenia (PIS) | Pravno-informacijski sistem Republike Slovenije | 1 | law | pisrs.si |

### UA (4 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Research Service of the Verkhovna Rada of Ukraine | Дослідницька служба Верховної Ради України | 2 | official_guidance | research.rada.gov.ua |
| State Service of Ukraine on Food Safety and Consumer Protection | Державна служба України з безпечності харчових продуктів та захисту споживачів | 1 | official_guidance | dpss.gov.ua |
| Verkhovna Rada of Ukraine | Верховна Рада України | 1 | law | zakon.rada.gov.ua |

### UG (4 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Government of Uganda |  | 1 | law | faolex.fao.org |
| Ministry of Agriculture, Animal Industry and Fisheries and Ministry of Health, Uganda | Ministry of Agriculture, Animal Industry and Fisheries; Ministry of Health | 1 | official_guidance | www.agriculture.go.ug |
| Ministry of Agriculture, Animal Industry and Fisheries, Uganda | Ministry of Agriculture, Animal Industry and Fisheries | 1 | official_guidance | www.agriculture.go.ug |
| Parliament of Uganda |  | 1 | law | faolex.fao.org |

### EG (3 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Egypt's Dar al-Ifta (government fatwa institution) | Dar al-Ifta al-Misriyyah | 1 | official_guidance | www.dar-alifta.org |
| Egypt, presentation at a WOAH One Health workshop in Manama, Bahrain (affiliation not printed beyond a veterinary epidemiologist) | Egypte (présentation à un atelier One Health de l'OMSA, Manama) | 1 | official_guidance | rr-middleeast.woah.org |
| Presidency of Egypt, Official Gazette (summary by FAOLEX and UNEP LEAP) | رئاسة الجمهورية، الجريدة الرسمية (ملخص FAOLEX / UNEP LEAP) | 1 | law | leap.unep.org |

### GR (3 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Hellenic Veterinary Medical Society | Ελληνική Κτηνιατρική Εταιρεία | 1 | guideline | hvms.gr |
| Ministry of the Interior, National Register of Companion Animals | Υπουργείο Εσωτερικών, Εθνικό Μητρώο Ζώων Συντροφιάς | 1 | official_guidance | pet.gov.gr |
| National Printing Office (Government Gazette) | Εθνικό Τυπογραφείο (ΦΕΚ) | 1 | law | dsanet.gr |

### LU (3 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Guichet.lu (Luxembourg government citizen portal) | Guichet.lu | 1 | official_guidance | guichet.public.lu |
| Luxembourg Veterinary and Food Administration (ALVA) | Administration luxembourgeoise vétérinaire et alimentaire (ALVA) | 1 | official_guidance | agriculture.public.lu |
| Memorial of the Grand Duchy of Luxembourg (official gazette) | Mémorial du Grand-Duché de Luxembourg | 1 | law | walfer.lu |

### MU (3 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Animal Welfare Unit, Livestock and Veterinary Division, Ministry of Agro-Industry and Food Security, Mauritius |  | 1 | official_guidance | rr-africa.woah.org |
| Mauritius Society for Animal Welfare (MSAW) | Mauritius Society for Animal Welfare | 1 | official_guidance | msaw-mu.org |
| Parliament of Mauritius |  | 1 | law | faolex.fao.org |

### NG (3 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Enugu State Government, Nigeria | Enugu State Government | 1 | law | faolex.fao.org |
| Federal Ministry of Agriculture and Rural Development, Department of Veterinary and Pest Control Services, Nigeria | Federal Ministry of Agriculture and Rural Development, Department of Veterinary and Pest Control Services | 1 | official_guidance | rr-africa.woah.org |
| Federal Ministry of Agriculture and Rural Development, Federal Ministry of Health and Federal Ministry of Environment, Nigeria | Federal Ministry of Agriculture and Rural Development, Federal Ministry of Health, Federal Ministry of Environment | 1 | official_guidance | faolex.fao.org |

### RS (3 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Agriculture, Trade, Forestry and Water Management of Serbia | Министарство пољопривреде, трговине, шумарства и водопривреде Републике Србије | 2 | law | faolex.fao.org |
| National Assembly of the Republic of Serbia (Official Gazette) | Narodna skupština Republike Srbije (Službeni glasnik RS) | 1 | law | www.paragraf.rs |

### VN (3 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Hai Phong Sub-Department of Fisheries, Livestock and Veterinary Medicine | Chi cục Thủy sản, Chăn nuôi và Thú y Hải Phòng | 1 | official_guidance | cdn.haiphong.gov.vn |
| Ministry of Agriculture and Environment, Vietnam | Bộ Nông nghiệp và Môi trường | 1 | law | datafiles.chinhphu.vn |
| People's Committee of Tan Phong ward, Lai Chau province | Ủy ban nhân dân phường Tân Phong, tỉnh Lai Châu | 1 | official_guidance | tanphong.laichau.gov.vn |

### ZM (3 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Government of the Republic of Zambia |  | 2 | law | faolex.fao.org |
| Department of Veterinary Services, Ministry of Fisheries and Livestock, Zambia |  | 1 | official_guidance | rr-africa.woah.org |

### BG (2 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Centre for Risk Assessment in the Food Chain, Ministry of Agriculture and Food | Център за оценка на риска по хранителната верига, Министерство на земеделието и храните | 1 | official_guidance | corhv.government.bg |
| National Assembly of Bulgaria | Народно събрание на Република България | 1 | law | ecity.veliko-tarnovo.bg |

### CR (2 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Costa Rica National Animal Health Service (SENASA) | Servicio Nacional de Salud Animal (SENASA), Costa Rica | 1 | official_guidance | www.senasa.go.cr |
| President and Ministry of Health of Costa Rica | Presidencia de la República y Ministerio de Salud de Costa Rica | 1 | law | www.animallaw.info |

### EC (2 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ecuadorian Phyto and Zoosanitary Regulation and Control Agency (Agrocalidad) | Agencia de Regulación y Control Fito y Zoosanitario (Agrocalidad) | 2 | official_guidance | www.gob.ec |

### LK (2 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Blackhall Publishing (Laws of Sri Lanka, srilankalaw.lk) |  | 1 | law | www.srilankalaw.lk |
| Public Health Veterinary Services, Ministry of Health, Sri Lanka |  | 1 | official_guidance | rr-asia.woah.org |

### MK (2 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Assembly of North Macedonia, Parliamentary Institute | Собрание на Република Северна Македонија, Парламентарен институт | 1 | official_guidance | www.sobranie.mk |
| Food and Veterinary Agency of North Macedonia | Агенција за храна и ветеринарство | 1 | law | faolex.fao.org |

### MM (2 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Department of Public Health, Ministry of Health of Myanmar | Department of Public Health, Ministry of Health, Myanmar | 1 | official_guidance | rr-asia.woah.org |
| Livestock Breeding and Veterinary Department of Myanmar | Livestock Breeding and Veterinary Department, Ministry of Agriculture, Livestock and Irrigation | 1 | official_guidance | rr-asia.woah.org |

### OM (2 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Directorate General of Customs, Royal Oman Police (permit of the Veterinary Quarantine Department, Ministry of Agriculture, Fisheries Wealth and Water Resources) | Directorate General of Customs, Royal Oman Police (permit of the Ministry of Agriculture, Fisheries Wealth and Water Resources) | 1 | official_guidance | customs.gov.om |
| Oman Airports Management Company (Muscat International Airport) | Oman Airports Management Company | 1 | industry | www.omanairports.co.om |

### RU (2 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Federal Service for Veterinary and Phytosanitary Surveillance (Rosselkhoznadzor) | Федеральная служба по ветеринарному и фитосанитарному надзору (Россельхознадзор) | 1 | official_guidance | fsvps.gov.ru |
| Rossiyskaya Gazeta (official publication) | Российская газета (официальное опубликование) | 1 | law | rg.ru |

### SA (2 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Environment, Water and Agriculture, Saudi Arabia |  | 2 | official_guidance | www.mewa.gov.sa |

### TZ (2 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Parliament of the United Republic of Tanzania | Bunge la Jamhuri ya Muungano wa Tanzania | 1 | law | www.tanzanialaws.com |
| The United Republic of Tanzania (Ministry of Livestock and Fisheries and partner ministries) | Jamhuri ya Muungano wa Tanzania | 1 | official_guidance | static1.squarespace.com |

### XK (2 rows)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Food and Veterinary Agency of Kosovo | Agjencia e Ushqimit dhe Veterinarisë | 2 | official_guidance | auvk.rks-gov.net |

### AL (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Council of Ministers of Albania | Këshilli i Ministrave i Republikës së Shqipërisë | 1 | law | faolex.fao.org |

### BA (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Parliamentary Assembly of Bosnia and Herzegovina | Parlamentarna skupština Bosne i Hercegovine | 1 | law | faolex.fao.org |

### BD (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Government of Bangladesh, Ministry of Law, Justice and Parliamentary Affairs | গণপ্রজাতন্ত্রী বাংলাদেশ সরকার, আইন মন্ত্রণালয় | 1 | law | bdlaws.minlaw.gov.bd |

### BO (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Presidency of the Plurinational State of Bolivia | Presidencia del Estado Plurinacional de Bolivia | 1 | law | faolex.fao.org |

### BT (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| National Centre for Animal Health, Department of Livestock, Bhutan | National Centre for Animal Health, Department of Livestock, Royal Government of Bhutan | 1 | official_guidance | rr-asia.woah.org |

### BW (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Department of Veterinary Services, Ministry of Agricultural Development and Food Security, Botswana |  | 1 | official_guidance | www.gov.bw |

### CU (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Council of State of Cuba (Official Gazette, Extraordinary No. 25) | Consejo de Estado de la República de Cuba (Gaceta Oficial Extraordinaria Nº 25) | 1 | law | faolex.fao.org |

### DO (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| National Congress of the Dominican Republic | Congreso Nacional de la República Dominicana | 1 | law | memoriahistorica.senadord.gob.do |

### ER (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Agriculture, State of Eritrea | State of Eritrea, Ministry of Agriculture | 1 | official_guidance | rr-africa.woah.org |

### ET (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Health and Ministry of Livestock and Fisheries, Federal Democratic Republic of Ethiopia | Federal Democratic Republic of Ethiopia, Ministry of Health and Ministry of Livestock and Fisheries | 1 | official_guidance | faolex.fao.org |

### GT (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Guatemalan Ministry of Agriculture, Livestock and Food, Animal Health Directorate (VISAR) | Ministerio de Agricultura, Ganadería y Alimentación, Dirección de Sanidad Animal (VISAR) | 1 | official_guidance | www.maga.gob.gt |

### IR (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Ministry of Health and Medical Education, Centre for Communicable Disease Management; Pasteur Institute of Iran | وزارت بهداشت، درمان و آموزش پزشکی، مرکز مدیریت بیماری‌های واگیر؛ انستیتو پاستور ایران | 1 | guideline | whc.iums.ac.ir |

### KH (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| General Directorate of Animal Health and Production, Cambodia | General Directorate of Animal Health and Production, Ministry of Agriculture, Forestry and Fisheries, Cambodia | 1 | official_guidance | rr-asia.woah.org |

### KY (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Cayman Islands Department of Agriculture, Veterinary Services | Department of Agriculture, Veterinary Services, Cayman Islands | 1 | official_guidance | doa.gov.ky |

### LT (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Minister of Environment of Lithuania | Lietuvos Respublikos aplinkos ministras | 1 | law | e-seimas.lrs.lt |

### MG (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Veterinary Services Directorate, Ministry of Agriculture, Livestock and Fisheries, Madagascar | Direction des Services Vétérinaires, Ministère de l'Agriculture, de l'Elevage et de la Pêche, Madagascar | 1 | official_guidance | rr-africa.woah.org |

### MO (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Legislative Assembly of the Macao Special Administrative Region | 澳門特別行政區立法會 | 1 | law | faolex.fao.org |

### NA (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Legal Assistance Centre, Namibia (annotated copy of Government Notice 358 of 2018) | Legal Assistance Centre (annotated statutes), republishing Government Notice 358 of 2018 | 1 | law | www.lac.org.na |

### NI (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Nicaraguan Ministry of Health | Ministerio de Salud de Nicaragua | 1 | official_guidance | www.minsa.gob.ni |

### NP (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Law Commission of Nepal |  | 1 | law | faolex.fao.org |

### PK (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| University of Veterinary and Animal Sciences, Lahore (UVAS) | University of Veterinary and Animal Sciences, Lahore | 1 | official_guidance | uvas.edu.pk |

### PR (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Legislative Assembly of Puerto Rico | Asamblea Legislativa de Puerto Rico | 1 | law | faolex.fao.org |

### PY (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Congress of Paraguay (Congress Library and Central Archive) | Congreso de la Nación Paraguaya (Biblioteca y Archivo Central del Congreso) | 1 | law | www.bacn.gov.py |

### RW (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Rwanda Biomedical Centre, Rwanda | Rwanda Biomedical Centre | 1 | official_guidance | rbc.gov.rw |

### SV (1 row)

| Publisher | Name as published | Rows | Kind | Sites |
|---|---|---|---|---|
| Legislative Assembly of El Salvador | Asamblea Legislativa de la República de El Salvador | 1 | law | faolex.fao.org |
