import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

knowledge_base = {
    "meta": {
        "title": "All-India National-Level Quiz Competition on Telecom Sector in India",
        "subtitle": "Information Booklet (Version 1.2) — Complete Study & Memorisation System",
        "eligibility": "Classes 9 to 12",
        "competition_rounds": [
            {"round": "Round 1", "level": "School level (online)", "details": "Teams compete within their school. One team from each school moves ahead."},
            {"round": "Round 2", "level": "State / UT level (online)", "details": "School winners compete within their State or Union Territory. One team from each State/UT moves ahead."},
            {"round": "Round 3", "level": "Zonal level", "details": "State and UT teams compete zone-wise; six teams are shortlisted. Date: 1 February 2027."},
            {"round": "Round 4", "level": "National level (Grand Finale)", "details": "Shortlisted teams meet in the Grand Finale. Date: 2 February 2027 at Dr. Ambedkar International Centre, New Delhi."}
        ]
    },
    "domains": [
        {
            "id": 1,
            "code": "01",
            "title": "History of Telecommunications and Its Evolution",
            "hindi_title": "दूरसंचार का इतिहास और उसका विकास",
            "pages": "5-9",
            "tagline": "From dots and dashes on a telegraph wire to 5G on a phone in your pocket.",
            "learning_goals": [
                "What 'telecommunication' actually means",
                "How the telegraph and telephone reached India",
                "The people behind India's telecom story",
                "Key milestones from 1850 to 5G",
                "How 1G, 2G, 3G, 4G and 5G differ",
                "What happens inside a mobile network (HLR, VLR, MSC)"
            ],
            "sections": [
                {
                    "heading": "What is Telecommunication?",
                    "points": [
                        "Comes from Greek 'tele' (far) and Latin 'communicare' (to share).",
                        "Communication over a distance using electronic or electromagnetic means: wires, radio waves, light in a fibre, or signals bounced off a satellite.",
                        "A letter carried by a postman travels far, but is NOT telecommunication because no electrical or electromagnetic signal carries it.",
                        "A two-way telephone call is a duplex system; a radio broadcast is one-way and one-to-many."
                    ]
                },
                {
                    "heading": "The Telegraph: The First Electric Messages",
                    "points": [
                        "Operators tapped a key switching electric current on/off along a wire using short 'dots' and long 'dashes' of Morse code (named after Samuel Morse, USA).",
                        "India's first experimental telegraph line was laid in 1850 and opened in 1851 between Kolkata and Diamond Harbour by Dr William Brooke O'Shaughnessy.",
                        "The telegram stayed in use for over 160 years before BSNL shut it down in 2013."
                    ]
                },
                {
                    "heading": "The Telephone, Exchanges & Switching",
                    "points": [
                        "Alexander Graham Bell invented the first practical telephone in 1876: microphone (transmitter) converts sound to electrical signal; earpiece converts it back to sound.",
                        "Telephone exchanges connect calls between subscribers. India's first exchanges opened in 1881-82 (Kolkata, Mumbai, Chennai; dated to 1882).",
                        "India's first automatic telephone exchange was installed in Shimla in 1913-14. The switching system directs a call to its destination.",
                        "Traditional landlines use copper wires/cables. First STD (Subscriber Trunk Dialling) in India ran between Lucknow and Kanpur; ISD enabled international direct dialling."
                    ]
                },
                {
                    "heading": "Indian Pioneers & Building India's Network",
                    "points": [
                        "In 1895, Jagadish Chandra Bose demonstrated wireless transmission of electromagnetic (millimetre) waves in Kolkata before Guglielmo Marconi's commercial patent.",
                        "India has been a member of the International Telecommunication Union (ITU) since 1869.",
                        "1984: C-DOT (Centre for Development of Telematics) set up; Sam Pitroda is known as the 'Father of the Indian Telecom Revolution'. Yellow PCO booths spread across towns and villages.",
                        "1985: Department of Posts and Telegraphs split into Department of Posts and Department of Telecommunications (DoT)."
                    ]
                },
                {
                    "heading": "1990s to 2020s: Internet, Mobile & Regulatory Era",
                    "points": [
                        "1992: Private cellular bids invited in 4 metros (Delhi, Mumbai, Kolkata, Chennai); licences (2 per city) issued November 1994.",
                        "31 July 1995: India's first commercial mobile call — Jyoti Basu (CM, West Bengal, Writers' Building Kolkata) called Sukh Ram (Union Minister of Communications, Sanchar Bhawan New Delhi).",
                        "15 August 1995: VSNL launched public commercial internet in India (acquired by Tata Group in 2002).",
                        "1997: TRAI established. 2000: BSNL formed from DoT's service operations.",
                        "2008: 3G launched in India (Delhi). 2009: World's first commercial 4G (LTE) in Stockholm. 2015: Digital India launched.",
                        "2018: Vodafone India and Idea Cellular merged to form Vodafone Idea (now Vi). 1 October 2022: 5G launched in India. 2023: Telecommunications Act replaced Indian Telegraph Act, 1885."
                    ]
                },
                {
                    "heading": "Mobile Generations (1G to 5G) & Classic GSM Core",
                    "points": [
                        "1G: Analog, voice calls only, no data.",
                        "2G: Digital voice + SMS; main standard GSM; MMS added pictures/sound. 2.5G (GPRS ~171 kbps peak, EDGE) brought packet-based data.",
                        "3G: Widespread mobile internet & video calling; ITU IMT-2000 targets (~2 Mbps stationary, 384 kbps moving); HSPA upgrade.",
                        "4G: Fast mobile broadband via LTE; fully IP-based packet-switched core; voice travels as data packets via VoLTE.",
                        "5G: Very high speed, very low delay, massive devices. Speed ladder: GPRS -> HSPA -> LTE -> 5G.",
                        "Classic GSM databases: HLR (Home Location Register, permanent subscriber record), VLR (Visitor Location Register, temporary visiting record), MSC (Mobile Switching Centre, routes calls).",
                        "Why digital won: Analog copies wave shape and noise accumulates; digital converts info into bits for reliable processing, compression, and protection."
                    ]
                }
            ],
            "callouts": [
                {"type": "did_you_know", "title": "SOS Meaning", "text": "SOS (three dots, three dashes, three dots) does NOT stand for 'Save Our Souls'. It was chosen because the Morse pattern is short, unbroken, and unmistakable even through heavy noise."},
                {"type": "remember", "title": "Prefix 0 Rule", "text": "Since January 2021, calls from a landline to a mobile number must be prefixed with 0."}
            ],
            "key_terms": [
                {"term": "Telegraph", "meaning": "Early electric system that sent coded messages along wires"},
                {"term": "Telephone exchange", "meaning": "Facility that connects calls between subscribers"},
                {"term": "STD / ISD", "meaning": "Subscriber Trunk Dialling / International Subscriber Dialling"},
                {"term": "PCO", "meaning": "Public Call Office, the public phone booths of the 1980s and 90s"},
                {"term": "GSM", "meaning": "Global System for Mobile Communications, the main 2G standard"},
                {"term": "SMS / MMS", "meaning": "Short Message Service / Multimedia Messaging Service"},
                {"term": "LTE", "meaning": "Long Term Evolution, the main 4G technology"},
                {"term": "HLR / VLR", "meaning": "Home and Visitor Location Registers in a mobile network"}
            ],
            "quick_revision": [
                "India's telegraph began in 1850 (Kolkata to Diamond Harbour); the telegram ended in 2013.",
                "Bell's telephone: 1876. India's first exchanges: 1882. First automatic exchange: Shimla (1913-14). First STD: Lucknow-Kanpur.",
                "India joined the ITU in 1869. C-DOT: 1984. P&T split: 1985. TRAI: 1997. BSNL: 2000.",
                "First mobile call: 31 July 1995 (Writers' Building, Kolkata to Sanchar Bhawan, New Delhi). Internet by VSNL: 15 August 1995.",
                "1G analog voice; 2G digital voice & SMS; 3G mobile internet; 4G all-IP broadband; 5G from 1 October 2022."
            ]
        },
        {
            "id": 2,
            "code": "02",
            "title": "General Awareness about DoT and the Telecom Sector",
            "hindi_title": "दूरसंचार विभाग (DoT) और दूरसंचार क्षेत्र के बारे में सामान्य जानकारी",
            "pages": "10-15",
            "tagline": "Who runs India's telecom sector, how phones connect, EMF safety, and disaster telecom.",
            "learning_goals": [
                "Role of DoT, TRAI, TDSAT, TEC, TCIL, and ITU",
                "How a phone, SIM, and tower (BTS) work together",
                "Why calls drop and signals weaken",
                "Everyday services: roaming, MNP, toll-free, VoWiFi",
                "Radio waves, frequency, and units",
                "Mobile towers, EMF and safety limits",
                "How telecom helps during disasters"
            ],
            "sections": [
                {
                    "heading": "Who's Who in Indian Telecom",
                    "points": [
                        "Telecommunications is in the Union List of the Constitution of India (Central Government makes laws & policies).",
                        "Ministry of Communications has two departments: Department of Telecommunications (DoT) and Department of Posts.",
                        "DoT HQ is Sanchar Bhawan, New Delhi. DoT makes/administers policy, issues licences (authorisations), manages/auctions spectrum, sets EMF limits, and prevents telecom misuse/fraud.",
                        "Television broadcasting licences are issued by the Ministry of Information and Broadcasting (MIB), NOT DoT.",
                        "India has 22 Licensed Service Areas (LSAs). LSA field units (formerly TERM cells, earlier VTM cells) check EMF compliance, local security, quality, and disaster restoration.",
                        "Operators (not DoT) choose tower sites and get local authority permissions. CCA handles state revenue/pensions; DoT's IR Wing coordinates with ITU."
                    ]
                },
                {
                    "heading": "Regulator, Tribunal & Global Bodies",
                    "points": [
                        "TRAI (1997, TRAI Act 1997): Independent regulator for tariffs and QoS; protects consumers; mandated searchable mobile coverage maps with last-update dates.",
                        "TDSAT: Settles disputes between licensor, licensees, service providers, and consumers; hears appeals.",
                        "TEC: Telecommunication Engineering Centre — sets technical standards, tests and certifies telecom equipment.",
                        "TCIL: PSU under DoT providing global telecom engineering consultancy.",
                        "ITU: UN specialised agency headquartered in Geneva; ensures global interoperability. World Telecom and Information Society Day = 17 May."
                    ]
                },
                {
                    "heading": "Service Providers & How Your Phone Connects",
                    "points": [
                        "TSPs: Public — BSNL (pan-India) and MTNL (Delhi & Mumbai; run by BSNL since 1 January 2025); Private — Bharti Airtel, Reliance Jio, Vodafone Idea (Vi). A SIM-selling shop is a Point of Sale (PoS).",
                        "By telephone subscribers, India is the world's second-largest telecom market.",
                        "You need a SIM (Subscriber Identity Module, authenticates subscriber) and network coverage.",
                        "Phone connects to nearest suitable BTS (Base Transceiver Station / mobile tower); area served = a cell; passing a live call between cells = handover."
                    ]
                },
                {
                    "heading": "Signal, Coverage, Speed & Quality Terms",
                    "points": [
                        "Signal strength is measured in dBm; a dead zone has little/no usable coverage.",
                        "Reinforced concrete, metal-coated window glass, and dense brick walls weaken indoor signals most. Battery drains faster in lifts/basements because the phone transmits at higher power.",
                        "Strong signal bars don't guarantee fast internet due to network congestion or limited bandwidth.",
                        "Drive tests measure highway/remote coverage; Network Operations Centres (NOCs) monitor 24/7. Unauthorised signal boosters are illegal and cause interference.",
                        "Key metrics: QoS, CSSR (Call Setup Success Rate), service outage, PLMN identity, ARPU (Average Revenue Per User), Tele-density (connections per 100 people)."
                    ]
                },
                {
                    "heading": "Everyday Services, Radio Waves & Units",
                    "points": [
                        "Voice, SMS, internet, broadband, roaming, MNP, prepaid/postpaid, toll-free (called party pays), caller tune, missed call alert, IVR, video call/conference, VoWiFi (calls over Wi-Fi) are telecom services. Postal parcel delivery is NOT.",
                        "India's country calling code is +91; standard Indian mobile number has 10 digits. Bluetooth connects nearby devices.",
                        "Radio waves are electromagnetic waves travelling at the speed of light (sound is NOT electromagnetic).",
                        "Frequency is measured in hertz (Hz): 1 kHz = 1,000 Hz; 1 MHz = 1,000 kHz; 1 GHz = 1,000 MHz. As frequency increases, wavelength decreases.",
                        "RF range: ~3 kHz to 300 GHz. FM radio: ~88-108 MHz. Modulation puts info onto a carrier signal."
                    ]
                },
                {
                    "heading": "EMF Safety & Telecom During Disasters",
                    "points": [
                        "Ionising radiation (X-rays, gamma rays) can damage cells/DNA. Non-ionising radiation (mobile phones, towers, Wi-Fi) cannot; its main established effect at very high RF levels is tissue heating. WHO confirms no adverse health effects within limits.",
                        "ICNIRP sets international guidelines. In 2012, India set tower limits at 1/10th of ICNIRP. For 5G base stations, limits were raised from 1 to 5 W/m² (Feb 2025) and 10 W/m² (Sep 2026), now aligned with ICNIRP.",
                        "RF exposure is measured as power density in W/m². Operators submit EMF self-certification at installation, after upgrades, and every 3 years. Check towers/request EMF measurement on Tarang Sanchar.",
                        "Disaster tools: Cell Broadcast (one-to-many alerts, bypasses SMS congestion), COW (Cell on Wheels), Intra-Circle Roaming (ICR), Amateur (Ham) radio, and reaching 112 even when 'Emergency calls only' appears."
                    ]
                }
            ],
            "callouts": [
                {"type": "did_you_know", "title": "2.4 GHz Interference", "text": "Home Wi-Fi often uses the 2.4 GHz band. Microwave ovens and Bluetooth speakers use the same band, which is why heating food can sometimes slow your Wi-Fi."},
                {"type": "stay_safe", "title": "No Unauthorised Boosters", "text": "Do not buy or install unauthorised mobile signal boosters — they interfere with nearby towers and degrade network quality for everyone."}
            ],
            "key_terms": [
                {"term": "DoT", "meaning": "Department of Telecommunications, Ministry of Communications"},
                {"term": "TRAI / TDSAT", "meaning": "Regulator (1997) / Disputes and appeals tribunal"},
                {"term": "LSA", "meaning": "Licensed Service Area; 22 in India"},
                {"term": "BTS", "meaning": "Base Transceiver Station, the mobile tower"},
                {"term": "Handover", "meaning": "Passing a live call from one cell to the next"},
                {"term": "Bandwidth", "meaning": "Capacity of a channel to carry data"},
                {"term": "Tele-density", "meaning": "Telephone connections per 100 people"},
                {"term": "EMF / RF", "meaning": "Electromagnetic Field / Radio Frequency"},
                {"term": "ICNIRP", "meaning": "International Commission on Non-Ionizing Radiation Protection"}
            ],
            "quick_revision": [
                "Ministry of Communications = DoT + Department of Posts. DoT HQ: Sanchar Bhawan, New Delhi. Telecom is in the Union List.",
                "TRAI regulates tariffs & QoS; TDSAT settles disputes; TEC sets standards & certifies equipment; ITU is in Geneva; World Telecom Day is 17 May.",
                "Frequency is measured in hertz; 1 GHz = 1000 MHz; radio waves travel at the speed of light; sound is not electromagnetic.",
                "DoT sets tower EMF limits: 1/10th of ICNIRP in 2012; for 5G raised to 5 W/m² (2025) and 10 W/m² (2026); now aligned with ICNIRP. Check towers on Tarang Sanchar.",
                "Disasters: Cell Broadcast, COW, Intra-Circle Roaming, Ham radio, and 112 through any network."
            ]
        },
        {
            "id": 3,
            "code": "03",
            "title": "Digital India and Telecom Infrastructure",
            "hindi_title": "डिजिटल इंडिया और दूरसंचार अवसंरचना",
            "pages": "16-20",
            "tagline": "Fibre under roads, cables under the sea, towers, data centres, and internet fundamentals.",
            "learning_goals": [
                "The goals of the Digital India programme",
                "How e-governance reaches villages",
                "How optical fibre and submarine cables work",
                "How a tower connects to the internet",
                "Internet basics: IP, DNS, routers, bits and bytes",
                "India's broadband targets for 2030 (NBM 2.0)"
            ],
            "sections": [
                {
                    "heading": "Digital India & E-Governance",
                    "points": [
                        "Launched in 2015 to transform India into a digitally empowered society and knowledge economy.",
                        "Three vision areas: (1) Digital infrastructure as a core utility, (2) Governance and services on demand, (3) Digital empowerment of citizens.",
                        "DigiLocker: securely store, access & share govt documents. UMANG: single app for pan-India e-governance. Common Services Centres (CSCs): village-level G2C centres.",
                        "Digital divide (access gap), Digital inclusion (everyone can access/use), Digital literacy (ability to use safely/effectively), Accessibility features (e.g., screen readers)."
                    ]
                },
                {
                    "heading": "Optical Fibre & Submarine Cables",
                    "points": [
                        "Optical Fibre Cable (OFC) carries pulses of light through glass/plastic strands via total internal reflection.",
                        "Beats copper: higher bandwidth, lower signal loss, higher light frequencies. Optical transceivers convert electrical <-> light signals.",
                        "FTTH (Fibre To The Home) often uses GPON (Gigabit Passive Optical Network). Dark fibre = laid fibre not yet in use.",
                        "Submarine cables carry over 95% of India's international internet & voice traffic.",
                        "Five international cable landing station cities: Mumbai (main hub), Chennai, Kochi, Tuticorin, Thiruvananthapuram. Planned I-2SEA cable (India-Malaysia-Singapore) has dual landing stations at Machilipatnam and South Chennai."
                    ]
                },
                {
                    "heading": "From Your Phone to the Internet",
                    "points": [
                        "1. Phone to tower via radio = Radio Access Network (RAN).",
                        "2. Tower to core network = Backhaul (optical fibre or microwave radio).",
                        "3. Core network manages connections and routes data.",
                        "4. Data centres store/process data; IXPs (Internet Exchange Points) let networks exchange traffic directly; CDNs (Content Delivery Networks) cache content closer to users.",
                        "Towers keep battery banks for backup power; Green Telecom uses solar/renewable energy; networks rely on time synchronisation."
                    ]
                },
                {
                    "heading": "Internet Basics, Speeds & NBM 2.0 (2030)",
                    "points": [
                        "ISP gives internet access. IPv4 = 32 bits; IPv6 = 128 bits (needed for billions of IoT/new devices). DHCP assigns IPs automatically; NAT shares one public IP.",
                        "DNS translates domain names (e.g. dot.gov.in) into IP addresses. URL is the full web address. ICANN coordinates global IP allocation.",
                        "Modem modulates/demodulates; Router directs packets between networks; PoE (Power over Ethernet) carries power + data on one cable; TCP (reliable delivery); SIP (sets up/ends voice & video sessions); OTT delivers content over internet.",
                        "Fixed broadband (FTTH, DSL) vs Mobile broadband (3G, 4G, 5G; 2.5G is too slow to count).",
                        "1 byte = 8 bits. 100 Mbps / 8 = 12.5 MB/s. 1 Gbps = 1,000 Mbps. Video calls need low latency and low packet loss more than raw speed.",
                        "NBM 2.0 targets for 2030: ~2.70 lakh villages on OFC at 95% uptime; 90% anchor institutions (schools, PHCs, Anganwadis, Panchayats) with broadband; >=100 Mbps avg fixed-broadband download speed; 30% mobile towers on sustainable energy.",
                        "GatiShakti Sanchar portal = single window for Right of Way (RoW) approvals; PM Gati Shakti National Master Plan maps towers, fibre & Wi-Fi hotspots."
                    ]
                }
            ],
            "callouts": [
                {"type": "remember", "title": "Speed vs Latency", "text": "If a video call freezes despite high download speed, check latency (delay) and packet loss — real-time calls need low delay more than raw speed."}
            ],
            "key_terms": [
                {"term": "OFC / FTTH", "meaning": "Optical Fibre Cable / Fibre To The Home"},
                {"term": "GPON", "meaning": "Gigabit Passive Optical Network"},
                {"term": "RAN", "meaning": "Radio Access Network, the phone-to-tower link"},
                {"term": "Backhaul", "meaning": "Link from tower to core network (fibre or microwave)"},
                {"term": "DNS / URL", "meaning": "Domain Name System / Uniform Resource Locator"},
                {"term": "ISP / IXP", "meaning": "Internet Service Provider / Internet Exchange Point"},
                {"term": "CSC", "meaning": "Common Services Centre"},
                {"term": "Mbps", "meaning": "Megabits per second"}
            ],
            "quick_revision": [
                "Digital India: launched 2015; three vision areas: infrastructure, services on demand, empowerment.",
                "Optical fibre works by total internal reflection of light; submarine cables carry 95%+ of international traffic; main landing hub: Mumbai.",
                "Tower to core = backhaul. Phone to tower = RAN.",
                "IPv4 = 32 bits, IPv6 = 128 bits; DNS turns names into IP addresses; 1 byte = 8 bits; 100 Mbps ≈ 12.5 MB/s.",
                "NBM 2.0 targets for 2030: 2.70 lakh villages on fibre, 90% anchor institutions, 100 Mbps, 30% green towers."
            ]
        },
        {
            "id": 4,
            "code": "04",
            "title": "Important National Initiatives and Achievements",
            "hindi_title": "महत्वपूर्ण राष्ट्रीय पहल और उपलब्धियाँ",
            "pages": "21-23",
            "tagline": "India's telecom milestones, UPI & JAM, PM-WANI, CBuD, Sanchar Mitra, SACHET, and India Stack.",
            "learning_goals": [
                "India's major telecom milestones",
                "How UPI and mobile banking spread",
                "The JAM trinity and Direct Benefit Transfer",
                "How PM-WANI builds public Wi-Fi",
                "Call Before u Dig, Sanchar Mitra and SACHET",
                "Digital platforms for learning and health"
            ],
            "sections": [
                {
                    "heading": "India's Achievements at a Glance",
                    "points": [
                        "2nd-largest telecom market by telephone subscribers and 2nd-largest internet users (after China).",
                        "In 2025, total internet connections crossed 100 crore (1 billion) in June 2025 TRAI data; broadband alone crossed 100 crore in November 2025.",
                        "Oct 2022 - 2024: one of the fastest 5G rollouts in the world, covering almost all districts.",
                        "Transformed from importing phones to becoming a top mobile handset manufacturer and exporter.",
                        "India Mobile Congress (IMC): annual flagship telecom event showcasing 5G, 6G, AI & digital tech."
                    ]
                },
                {
                    "heading": "UPI, *99# & the JAM Trinity",
                    "points": [
                        "UPI (Unified Payments Interface) developed by NPCI (National Payments Corporation of India). BHIM is a UPI-based app.",
                        "Even on a basic phone without internet, UPI banking works via USSD code *99# from your registered number.",
                        "JAM Trinity = Jan Dhan bank accounts + Aadhaar (issued by UIDAI) + Mobile phones -> enables Direct Benefit Transfer (DBT) without middlemen."
                    ]
                },
                {
                    "heading": "PM-WANI: Public Wi-Fi for All",
                    "points": [
                        "Prime Minister Wi-Fi Access Network Interface (approved by Union Cabinet in December 2020) — DoT's decentralised public Wi-Fi scheme.",
                        "Public Data Office (PDO): local shop/entity setting up Wi-Fi hotspots — NO licence and NO fee needed.",
                        "PDO Aggregator (PDOA): groups PDOs and handles authorisation & accounting.",
                        "App Provider: builds the app that finds hotspots & logs users in. Central Registry: keeps records of all players, maintained by C-DOT."
                    ]
                },
                {
                    "heading": "CBuD, Sanchar Mitra, SACHET & India Stack",
                    "points": [
                        "Call Before u Dig (CBuD): alerts owners of underground utility assets (fibre, gas pipes, water lines) before excavation.",
                        "Sanchar Mitra: DoT scheme involving students in telecom awareness, safety, and digital literacy.",
                        "SACHET: location-specific disaster alerts associated with NDMA (National Disaster Management Authority).",
                        "Learning & Health: SWAYAM (free online courses), DIKSHA (NCERT school platform with QR-coded textbooks), e-Sanjeevani (telemedicine).",
                        "India Stack: open digital public infrastructure — Aadhaar (identity), UPI (payments), DigiLocker (documents)."
                    ]
                }
            ],
            "callouts": [
                {"type": "stay_safe", "title": "UPI PIN Rule", "text": "You enter your UPI PIN ONLY to pay. You NEVER need to enter a PIN or scan a QR code to receive money."}
            ],
            "key_terms": [
                {"term": "UPI / NPCI", "meaning": "Unified Payments Interface / National Payments Corporation of India"},
                {"term": "*99#", "meaning": "USSD code for UPI banking on basic phones"},
                {"term": "JAM", "meaning": "Jan Dhan, Aadhaar, Mobile"},
                {"term": "DBT", "meaning": "Direct Benefit Transfer"},
                {"term": "PM-WANI", "meaning": "Prime Minister Wi-Fi Access Network Interface"},
                {"term": "PDO / PDOA", "meaning": "Public Data Office / PDO Aggregator"},
                {"term": "CBuD", "meaning": "Call Before u Dig"},
                {"term": "IMC", "meaning": "India Mobile Congress"}
            ],
            "quick_revision": [
                "India: 2nd-largest telecom market; internet connections crossed 100 crore in 2025; fastest 5G rollout.",
                "UPI developed by NPCI; *99# works without internet; JAM = Jan Dhan, Aadhaar, Mobile.",
                "PM-WANI (2020): PDOs need no licence or fee; PDOAs aggregate; Central Registry run by C-DOT.",
                "CBuD protects underground utilities; Sanchar Mitra involves students; SACHET (NDMA) sends disaster alerts."
            ]
        },
        {
            "id": 5,
            "code": "05",
            "title": "Secure Usage of Mobile Devices and Mobile Applications",
            "hindi_title": "मोबाइल उपकरणों और मोबाइल ऐप्स का सुरक्षित उपयोग",
            "pages": "24-27",
            "tagline": "IMEI & CEIR, safe apps & APK risks, strong passwords, 2FA, cyber hygiene, SAR & e-waste.",
            "learning_goals": [
                "What makes every phone unique (IMEI vs IMSI)",
                "What to do if your phone is lost or stolen",
                "How to pick safe apps and spot APK/permission traps",
                "Strong passwords, 2FA, MFA and encryption",
                "Safe habits on public Wi-Fi and chargers (juice jacking)",
                "Privacy, digital footprint (EXIF) and netiquette",
                "SAR limit and panic button",
                "Responsible disposal and e-waste"
            ],
            "sections": [
                {
                    "heading": "IMEI, IMSI, eSIM & Lost Phone Steps",
                    "points": [
                        "IMEI (International Mobile Equipment Identity) has 15 digits; dual-SIM phones have two IMEIs. Dial *#06# to view.",
                        "IMEI identifies the handset; IMSI (stored in SIM) identifies the subscriber.",
                        "eSIM is embedded and activated digitally by downloading a carrier profile.",
                        "If phone is lost/stolen: (1) Call operator immediately to block SIM & request duplicate (stops SMS OTP misuse), (2) File police complaint with IMEIs, (3) Block handset via CEIR on Sanchar Saathi (works even if thief swaps SIM), (4) Remote locate/erase, (5) Submit unblock request via CEIR if recovered.",
                        "Buying second-hand phone: dial *#06# and SMS 'KYM <15-digit IMEI>' to 14422 or check KYM on Sanchar Saathi."
                    ]
                },
                {
                    "heading": "Safe Apps, Sideloading & Passwords",
                    "points": [
                        "Download only from official app stores (Google Play, Apple App Store, Microsoft Store). Check developer, reviews, and permissions.",
                        "Installing an APK outside the official store is sideloading; scammers send fake '.apk' files on WhatsApp/Telegram disguised as 'RTO E-Challan', 'Wedding Invitation', or 'PM Scholarship Form'.",
                        "Strong passwords mix uppercase, lowercase, numbers, and special characters; avoid personal details; use unique passwords per account against brute-force attacks.",
                        "2FA uses two verification factors (e.g., password + OTP); MFA is the best control to stop account takeover."
                    ]
                },
                {
                    "heading": "Encryption, Cyber Hygiene & Privacy",
                    "points": [
                        "End-to-end encryption lets only sender and receiver read messages; 's' in https:// means secure; VPN creates an encrypted tunnel.",
                        "Avoid banking on public Wi-Fi (use mobile data or trusted VPN). Juice jacking = compromised public USB charging ports stealing data/installing malware (use your own charger & wall socket).",
                        "Original photo files carry EXIF metadata (can include exact GPS coordinates & phone model). Cyberbullying: don't join/forward, save evidence, report, tell a trusted adult/teacher."
                    ]
                },
                {
                    "heading": "SAR, Panic Button & E-Waste",
                    "points": [
                        "SAR (Specific Absorption Rate): India's handset limit is 1.6 W/kg averaged over 1 gram of tissue. Dial *#07# to check SAR value.",
                        "Panic button on Indian phones: press power button 3 times quickly to send an emergency call to 112.",
                        "Dispose of e-waste through authorised channels; before selling/giving away an old phone, back up, sign out, and factory reset."
                    ]
                }
            ],
            "callouts": [
                {"type": "remember", "title": "Block SIM First", "text": "Even if a lost phone is locked, a thief can put your SIM into another phone to receive SMS OTPs — block the SIM immediately."},
                {"type": "did_you_know", "title": "Second-Hand KYM Check", "text": "SMS KYM <15-digit IMEI> to 14422 or use KYM on Sanchar Saathi before buying a used phone."}
            ],
            "key_terms": [
                {"term": "CEIR", "meaning": "Central Equipment Identity Register, blocks lost or stolen phones"},
                {"term": "APK", "meaning": "Android Package Kit; sideloading is risky"},
                {"term": "VPN", "meaning": "Virtual Private Network"},
                {"term": "Juice jacking", "meaning": "Data theft through a tampered public USB charging port"}
            ],
            "quick_revision": [
                "IMEI = 15 digits; dual-SIM = two IMEIs; check with *#06#; check SAR with *#07# (limit 1.6 W/kg over 1 g).",
                "Lost phone: block SIM with operator -> police complaint -> block via CEIR on Sanchar Saathi.",
                "Second-hand phone: KYM to 14422.",
                "Apps only from official stores; deny unnecessary permissions; never install unknown .apk files.",
                "Strong unique passwords + MFA; https = secure; avoid banking on public Wi-Fi.",
                "Panic button: power button three times -> 112."
            ]
        },
        {
            "id": 6,
            "code": "06",
            "title": "Consumer Protection and Cybersecurity",
            "hindi_title": "उपभोक्ता संरक्षण और साइबर सुरक्षा",
            "pages": "28-34",
            "tagline": "Scams, Sanchar Saathi, spam control, SIM/KYC/porting rules, consumer rights & cyber laws.",
            "learning_goals": [
                "Phishing, smishing, vishing, spoofing & typosquatting",
                "Digital arrest, SIM swap, call forwarding/merging & AI scams",
                "Sanchar Saathi facilities (Chakshu, TAFCOP, CEIR, KYM)",
                "Where and how to report fraud (1930, cybercrime.gov.in, 112, 1098, 1909)",
                "Spam control: DND, 140-series, SMS headers (-P/-S/-T/-G)",
                "SIM, KYC, connection limits and porting rules",
                "Consumer Protection Act, 2019 & telecom rights",
                "IT Act 2000, DPDP Act 2023, agencies & cyber attacks"
            ],
            "sections": [
                {
                    "heading": "Social Engineering & Common Scams",
                    "points": [
                        "Three signals of social engineering: urgency, fear/greed, and request for OTP/PIN/money/details.",
                        "Phishing (fake messages/emails/sites), Smishing (SMS phishing), Vishing (voice call phishing), Spoofing (faking trusted source), Typosquatting (look-alike URLs like sb1-online-kyc.com or mybnak.com).",
                        "Digital arrest: fake CBI/Customs/police on video call — NO agency arrests anyone over a video call or takes money to settle cases.",
                        "Call forwarding trick (*401# + number) forwards calls/voice OTPs; Call merging trick merges your bank's OTP call; SIM swap causes sudden loss of network + bank alerts; 5G SIM upgrade scam (4G SIMs already work on 5G); Mobile tower scam (DoT/TRAI don't rent sites or issue NOCs).",
                        "AI voice cloning (defeat with a family 'safe word'), deepfakes, screen-sharing app traps, money mule traps."
                    ]
                },
                {
                    "heading": "Sanchar Saathi & Behind-the-Scenes Systems",
                    "points": [
                        "Sanchar Saathi (sancharsaathi.gov.in): Chakshu (report suspected fraud within last 30 days, even without losing money), TAFCOP (see SIMs in your name, mark 'Not My Number' / 'Not Required'), CEIR (block/unblock lost phones), KYM (verify IMEI), Report +91 spoofed international calls (also 1963 / 1800-110-420), Know Your Wireline ISP.",
                        "ASTR: DoT AI/ML tool to detect/remove connections taken on fake documents.",
                        "Digital Intelligence Platform (DIP) & Financial Fraud Risk Indicator (FRI, launched May 2025 by DoT — NOT RBI — classifies numbers Medium/High/Very High risk using I4C & Chakshu).",
                        "CLI spoofing (+91 spoofed calls; genuine overseas calls labelled 'International Call'); CNAP (Calling Name Presentation); illegal 'SIM box' exchanges busted by DoT."
                    ]
                },
                {
                    "heading": "Where to Report & Stopping Spam",
                    "points": [
                        "1930 & cybercrime.gov.in (I4C, MHA): financial cyber fraud — call in the golden hour; keep screenshots, transaction ID/UTR, fraudster's details.",
                        "112: single emergency number (replaced 100). 1098: CHILDLINE. 1909: DND/NCPR & spam complaints.",
                        "UCC (Unsolicited Commercial Communication): telemarketers must use 140 series for promo calls. Commercial SMS headers end in -P (Promotional), -S (Service), -T (Transactional), -G (Government), registered on TRAI's blockchain DLT system."
                    ]
                },
                {
                    "heading": "SIM, KYC & Porting Rules",
                    "points": [
                        "KYC recorded in CAF (PoI & PoA). Digital KYC uses live facial capture & liveness detection. DoT audits CAFs.",
                        "Max 9 mobile connections per person across operators (6 in Jammu & Kashmir, Assam, North-East).",
                        "Porting: SMS 'PORT <10-digit number>' to 1900 for UPC (postpaid dues must be cleared). 7-day lock against porting after SIM replacement. 24-hour withdrawal window via 'CANCEL <10-digit number>' to 1900. Permanently disconnected numbers aren't reissued for at least 90 days."
                    ]
                },
                {
                    "heading": "Consumer Rights, Cyber Laws & Agencies",
                    "points": [
                        "Consumer Protection Act, 2019: 6 rights (safety, informed, choose, heard, redressal, consumer awareness — NOT 'free unlimited data'). CCPA orders recalls/refunds.",
                        "Telecom protection: complain to customer care then appellate system; TRAI mandates voice-and-SMS-only vouchers; 28-day plans = ~13 recharges/year; Fair Usage Policy (FUP).",
                        "IT Act, 2000: Section 66C (identity theft), Section 66D (cheating by personation using computer resource), Section 66A (struck down by Supreme Court in 2015).",
                        "DPDP Act, 2023: Data Principal (you) & Data Fiduciary (organisation); verifiable parent/guardian consent for under-18; no tracking/targeted ads for children.",
                        "Agencies: CERT-In (MeitY; 2022 rule = keep system logs 180 days), Cyber Swachhta Kendra (free bot/malware removal tools), I4C (MHA; cybercrime.gov.in & 1930), NCIIPC (critical info infrastructure), NCCS (telecom security). Operators retain CDRs & IPDRs."
                    ]
                }
            ],
            "callouts": [
                {"type": "stay_safe", "title": "Chakshu vs 1930", "text": "Chakshu is for suspected fraudulent communication (no money lost yet). If money is lost, immediately call 1930 and report on cybercrime.gov.in."}
            ],
            "key_terms": [
                {"term": "Phishing / Smishing / Vishing", "meaning": "Fake message/site, SMS phishing, voice-call phishing"},
                {"term": "Chakshu / TAFCOP", "meaning": "Sanchar Saathi tools for suspected fraud reporting & checking SIMs in your name"},
                {"term": "FRI", "meaning": "Financial Fraud Risk Indicator (DoT, May 2025)"},
                {"term": "UCC / DND", "meaning": "Unsolicited Commercial Communication / Do Not Disturb (1909)"},
                {"term": "IT Act 66C / 66D", "meaning": "Identity theft / Cheating by personation (66A struck down in 2015)"},
                {"term": "DPDP Act 2023", "meaning": "Data Principal (user) & Data Fiduciary (organisation)"}
            ],
            "quick_revision": [
                "Smishing = SMS; vishing = voice; typosquatting = look-alike URL; digital arrest is always fake.",
                "Sanchar Saathi: Chakshu (within 30 days), TAFCOP, CEIR, KYM; spoofed +91 calls: 1963 / 1800-110-420.",
                "Money lost? 1930 & cybercrime.gov.in (I4C, MHA). Emergency: 112. Children: 1098. DND: 1909.",
                "Promotional calls: 140 series. SMS suffixes: -P, -S, -T, -G.",
                "Max SIMs: 9 (6 in J&K, Assam, NE). Port: PORT to 1900; no porting for 7 days after SIM swap; numbers reissued only after 90 days.",
                "IT Act 2000: 66C identity theft, 66D cheating by personation, 66A struck down. DPDP Act 2023: Data Principal, Data Fiduciary."
            ]
        },
        {
            "id": 7,
            "code": "07",
            "title": "5G and Next-Generation Telecommunications",
            "hindi_title": "5G और अगली पीढ़ी का दूरसंचार",
            "pages": "35-38",
            "tagline": "eMBB, URLLC & mMTC; 5G NR & 5GC; NSA vs SA; India's 5G Testbed; and the road to 6G.",
            "learning_goals": [
                "What makes 5G different from 4G (Speed, Delay, Scale)",
                "The three families of 5G use cases (eMBB, URLLC, mMTC)",
                "Latency, bandwidth and why both matter",
                "Building blocks of a 5G network (gNB, 5GC, SBA, NSA vs SA, VoNR)",
                "Real-world uses of 5G & network slicing",
                "India's 5G testbed and the road to 6G"
            ],
            "sections": [
                {
                    "heading": "What is 5G & Its Three Families",
                    "points": [
                        "5G launched in India on 1 October 2022; uses non-ionising RF waves.",
                        "ITU IMT-2020 targets: Speed (peak downlink 20 Gbps), Delay (latency down to ~1 ms), Scale (up to 1 million devices/km²).",
                        "Latency = travel time delay; Bandwidth = data-carrying capacity.",
                        "Three families: eMBB (Enhanced Mobile Broadband: HD/4K, VR/AR), URLLC (Ultra-Reliable Low-Latency Communication: ~1 ms, remote surgery, driverless vehicles, factory robots), mMTC (Massive Machine-Type Communication: smart meters, massive IoT sensors)."
                    ]
                },
                {
                    "heading": "Inside a 5G Network",
                    "points": [
                        "5G NR (New Radio) air interface; 5G base station = gNB.",
                        "5G Core (5GC) uses Service-Based Architecture (SBA); networks have control plane (signalling) & user plane (data). 4G core = Evolved Packet Core (EPC).",
                        "NSA (Non-Standalone) uses existing 4G core; SA (Standalone) uses independent end-to-end 5G Core. Reliance Jio was first in India to launch SA 'True 5G' (Oct 2022).",
                        "Voice: VoLTE (4G) vs VoNR / Vo5G (5G).",
                        "MIMO / Massive MIMO (many antennas), Beamforming (focuses energy toward users), Small cells (dense capacity in stadiums), Carrier aggregation (from LTE-Advanced), RSRP (signal strength measure).",
                        "mmWave (e.g. 26 GHz): huge bandwidth, shorter range, weaker wall penetration. Network slicing: multiple virtual networks on one physical network."
                    ]
                },
                {
                    "heading": "India's 5G Ecosystem & Road to 6G",
                    "points": [
                        "Indigenous 5G Testbed (dedicated May 2022): DoT-funded, built by 8 institutes led by IIT Madras (IIT Delhi, IIT Hyderabad, IIT Bombay, IIT Kanpur, IISc Bangalore, SAMEER, CEWiT). Bharat 5G portal; 100 5G Use Case Labs.",
                        "6G expected around 2030: Bharat 6G Vision (2023) roadmap; Bharat 6G Alliance aims for 10% of global 6G patents by 2030.",
                        "6G features: AI/ML central, terahertz (THz) & sub-THz bands up to 1 Tbps, ISAC (Integrated Sensing and Communication), Non-Terrestrial Networks (satellites & drones)."
                    ]
                }
            ],
            "callouts": [
                {"type": "did_you_know", "title": "Why is 5G Sometimes Slow?", "text": "Showing '5G' in a weak coverage area or crowded cell gives slower speeds; 5G is fast when signal and cell capacity are good."}
            ],
            "key_terms": [
                {"term": "5G NR / gNB", "meaning": "5G New Radio / 5G base station"},
                {"term": "eMBB, URLLC, mMTC", "meaning": "The three 5G use-case families"},
                {"term": "Latency", "meaning": "Delay for data to travel from source to destination"},
                {"term": "NSA / SA", "meaning": "Non-Standalone (4G core) / Standalone (5G core)"},
                {"term": "VoLTE / VoNR", "meaning": "Voice over LTE / Voice over New Radio"},
                {"term": "MIMO", "meaning": "Multiple Input Multiple Output"},
                {"term": "Network slicing", "meaning": "Virtual networks on one physical network"},
                {"term": "ISAC", "meaning": "Integrated Sensing and Communication"}
            ],
            "quick_revision": [
                "5G launched in India on 1 October 2022; uses non-ionising radio waves.",
                "IMT-2020: peak 20 Gbps; URLLC ~1 ms; up to 1 million devices/km².",
                "eMBB = speed; URLLC = reliability & low delay; mMTC = massive IoT.",
                "SA uses 5G Core; Jio launched first SA 5G. 4G core = EPC.",
                "5G Testbed led by IIT Madras. Bharat 6G Vision (2023): 6G by 2030; Bharat 6G Alliance targets 10% of 6G patents."
            ]
        },
        {
            "id": 8,
            "code": "08",
            "title": "Indigenous Technology and Manufacturing",
            "hindi_title": "स्वदेशी प्रौद्योगिकी और विनिर्माण",
            "pages": "39-42",
            "tagline": "Make in India, PLI/DLI, Semiconductor Mission, 5Gi, indigenous 4G/5G stack, Swadeshi 4G & MTCTE.",
            "learning_goals": [
                "Why self-reliance (Atmanirbhar Bharat) in telecom matters",
                "Make in India, PLI, DLI and India Semiconductor Mission",
                "Institutions: C-DOT, ITI Limited, TEC, BIS, TSDSI",
                "5Gi and India's indigenous 4G/5G stack & Swadeshi 4G",
                "Standards, testing and certification (MTCTE, Device Setu)",
                "Open RAN and trusted equipment"
            ],
            "sections": [
                {
                    "heading": "Self-Reliance, Policies & DSS",
                    "points": [
                        "Atmanirbhar Bharat benefits: jobs & growth, lower import bill, trusted national security.",
                        "Make in India (2014): India became the world's 2nd-largest mobile phone producer and a major exporter.",
                        "Local value addition = share of product value actually created within India (vs just assembling imported parts). OEM = Original Equipment Manufacturer.",
                        "PLI (Production Linked Incentive) rewards domestic telecom/networking sales; DLI (Design Linked Incentive) rewards Indian design.",
                        "India Semiconductor Mission (2021) builds chip & display manufacturing. 'DSS' approach (IMC 2025): Design in India, Solve for India, Scale from India."
                    ]
                },
                {
                    "heading": "Institutions & India's 5Gi / 4G Stack",
                    "points": [
                        "C-DOT (1984, under DoT): Govt telecom R&D centre. ITI Limited: India's first post-independence PSU (telecom manufacturing). TEC: tests & certifies telecom equipment. BIS: quality standards & registers phones/chargers. TSDSI: India's telecom standards body.",
                        "5Gi: India's own 5G radio standard via TSDSI, accepted by ITU in 2021 for wide-area rural coverage with fewer towers.",
                        "Indigenous 4G/5G stack consortium: C-DOT (4G core / EPC), Tejas Networks (RAN), TCS (system integrator), BSNL (rolled out nationwide). Software-driven and upgradable to 5G.",
                        "Swadeshi 4G: launched by PM on 27 September 2025 from Jharsuguda, Odisha, commissioning 97,500+ mobile towers."
                    ]
                },
                {
                    "heading": "Testing, Certification & Open RAN",
                    "points": [
                        "MTCTE (Mandatory Testing and Certification of Telecom Equipment): ensures notified telecom gear (like ONT, NOT household fans/fridges) meets technical & safety rules before deployment/sale.",
                        "Device Setu (ICDR): lets manufacturers/importers register devices & get free IMEI certificates to stop fake/duplicate IMEIs.",
                        "Open RAN: open, multi-vendor interoperable radio architecture opening doors for Indian manufacturers."
                    ]
                }
            ],
            "callouts": [
                {"type": "did_you_know", "title": "Assembled vs Made", "text": "A phone 'assembled in India' may still use mostly imported parts — raising local value addition is a key policy goal."}
            ],
            "key_terms": [
                {"term": "Atmanirbhar Bharat", "meaning": "Self-reliant India"},
                {"term": "PLI / DLI", "meaning": "Production Linked Incentive / Design Linked Incentive"},
                {"term": "C-DOT", "meaning": "Centre for Development of Telematics (1984)"},
                {"term": "TSDSI", "meaning": "India's telecom standards body; behind 5Gi"},
                {"term": "MTCTE", "meaning": "Mandatory Testing and Certification of Telecom Equipment"},
                {"term": "Open RAN", "meaning": "Open, multi-vendor radio access network"}
            ],
            "quick_revision": [
                "Make in India: 2014. India Semiconductor Mission: 2021. India: 2nd-largest mobile phone producer.",
                "Indigenous 4G stack: C-DOT core, Tejas Networks RAN, TCS integrator, rolled out by BSNL; upgradable to 5G.",
                "Swadeshi 4G launched 27 September 2025 from Jharsuguda, Odisha.",
                "5Gi: India's 5G standard via TSDSI, accepted by ITU in 2021, for rural coverage.",
                "TEC certifies equipment under MTCTE; BIS certifies phones & chargers; ITI was first post-independence PSU."
            ]
        },
        {
            "id": 9,
            "code": "09",
            "title": "BharatNet and Rural Connectivity",
            "hindi_title": "भारतनेट और ग्रामीण कनेक्टिविटी",
            "pages": "43-46",
            "tagline": "Connecting Gram Panchayats and remote villages via BharatNet, Digital Bharat Nidhi, 4G Saturation & island cables.",
            "learning_goals": [
                "Why rural connectivity & last-mile connectivity matter",
                "How BharatNet (NOFN) began and how it works",
                "The Amended BharatNet Programme (2023)",
                "How Digital Bharat Nidhi (DBN) funds rural telecom",
                "The 4G Saturation Project",
                "Undersea cables to India's islands (CANI & KLI)"
            ],
            "sections": [
                {
                    "heading": "BharatNet & Amended BharatNet Programme",
                    "points": [
                        "Rural tele-density measures rural connections per 100 people; last-mile connectivity is the final link to homes/premises.",
                        "BharatNet started as NOFN (National Optical Fibre Network) in 2011; original target ~2.5 lakh Gram Panchayats; DoT responsible; BBNL merged into BSNL in 2022.",
                        "Home FTTH installation under BharatNet is free (only monthly plan charged); tracked via mobile number or Demand ID.",
                        "Amended BharatNet Programme (approved 2023): covers ~2.64 lakh GPs + demand-based ~3.8 lakh villages; BSNL as Project Management Agency (PMA); IP-MPLS ring-based architecture (reroutes traffic if cut); BharatNet Udyami target = 1.5 crore rural home connections.",
                        "PIA (Project Implementation Agency) executes field deployment. OPGW (Optical Ground Wire) carries fibre along electricity transmission lines."
                    ]
                },
                {
                    "heading": "Digital Bharat Nidhi, 4G Saturation & Island Cables",
                    "points": [
                        "Telecommunications Act, 2023 replaced USOF with Digital Bharat Nidhi (DBN), overseen by Ministry of Communications (also supports R&D/pilots).",
                        "Three A's of Universal Service: Availability, Accessibility, Affordability.",
                        "4G Saturation Project (Cabinet approved 27 July 2022): targets ~24,680 uncovered villages using BSNL + indigenous 4G stack, funded via DBN.",
                        "Village check: ~20 signal samples at Anganwadi, Panchayat, school, market; 'covered' when >60% of 4G samples are stronger than about -110 dBm.",
                        "Island submarine cables: CANI (Chennai to Andaman & Nicobar Islands, ~2,300 km, USOF-funded) and KLI (Kochi to Lakshadweep)."
                    ]
                }
            ],
            "callouts": [
                {"type": "did_you_know", "title": "Why Ring Topology?", "text": "In a straight line, one cut disconnects every village beyond it. A ring topology forms a closed loop so traffic automatically flows the other way with no downtime."}
            ],
            "key_terms": [
                {"term": "GP", "meaning": "Gram Panchayat"},
                {"term": "NOFN", "meaning": "National Optical Fibre Network, BharatNet's original name (2011)"},
                {"term": "BBNL", "meaning": "Bharat Broadband Network Limited, merged into BSNL in 2022"},
                {"term": "USOF / DBN", "meaning": "Universal Service Obligation Fund / Digital Bharat Nidhi"},
                {"term": "Ring topology", "meaning": "Closed loop that reroutes traffic if a cable is cut"},
                {"term": "OPGW", "meaning": "Optical Ground Wire on power transmission lines"},
                {"term": "CANI / KLI", "meaning": "Chennai-Andaman & Nicobar / Kochi-Lakshadweep cables"}
            ],
            "quick_revision": [
                "BharatNet: fibre broadband to all GPs; began as NOFN in 2011; ~2.5 lakh GPs originally.",
                "BBNL merged into BSNL in 2022; DoT responsible; funded by DBN.",
                "Amended BharatNet (2023): ~2.64 lakh GPs, ~3.8 lakh villages, IP-MPLS ring, BSNL as PMA, 1.5 crore home connections.",
                "4G Saturation (July 2022): ~24,680 villages, by BSNL with indigenous 4G.",
                "CANI: Chennai-Andaman, ~2,300 km, USOF funded. KLI: Kochi-Lakshadweep."
            ]
        },
        {
            "id": 10,
            "code": "10",
            "title": "Research, Innovation and Emerging Technologies",
            "hindi_title": "अनुसंधान, नवाचार और उभरती प्रौद्योगिकियाँ",
            "pages": "47-49",
            "tagline": "AI, IoT & 13-digit M2M, cloud vs edge computing, blockchain, NFC, Li-Fi, QKD, TTDF & 5G Labs.",
            "learning_goals": [
                "How AI is used in telecom networks",
                "IoT and Machine-to-Machine (M2M) communication",
                "Cloud computing vs edge computing",
                "Blockchain, NFC, Li-Fi and Quantum Key Distribution (QKD)",
                "How TTDF funds Indian telecom R&D",
                "100 5G Use Case Labs and regulatory sandboxes"
            ],
            "sections": [
                {
                    "heading": "AI, IoT, M2M & Cloud vs Edge",
                    "points": [
                        "AI in telecom: predicts network faults (ML), optimises traffic, detects spam/fraud (DoT's ASTR), and will be central to 6G.",
                        "IoT connects physical devices (e.g. smartwatch, soil-moisture sensors, smart traffic lights). M2M needs no human; M2M SIM connections in India get 13-digit numbers (vs 10-digit ordinary numbers).",
                        "Cloud computing stores/processes on remote servers; Edge computing processes data close to where it is generated/used to cut delay (critical for 5G factory robots and smart roadside cameras)."
                    ]
                },
                {
                    "heading": "Blockchain, NFC, Li-Fi, QKD & Indian Innovation",
                    "points": [
                        "Blockchain: secure distributed ledger (linked entries across many computers; used by TRAI against spam).",
                        "NFC (Near Field Communication): very short-range contactless tap-to-pay. Li-Fi (Light Fidelity): wireless data using visible light.",
                        "QKD (Quantum Key Distribution): uses quantum physics to detect any eavesdropping on encryption keys (demonstrated by C-DOT & Indian researchers).",
                        "TTDF (Telecom Technology Development Fund): R&D grants for start-ups, MSMEs, academia & R&D institutions; 5% of DBN (formerly USOF) collections earmarked.",
                        "100 5G Use Case Labs: announced in Union Budget 2023-24 in higher educational institutions. Telecom Act 2023 allows regulatory sandboxes for testing new tech under relaxed rules."
                    ]
                }
            ],
            "callouts": [
                {"type": "remember", "title": "13-Digit M2M Numbers", "text": "Ordinary mobile connections in India have 10-digit numbers, while M2M SIM connections get 13-digit numbers."}
            ],
            "key_terms": [
                {"term": "AI / ML", "meaning": "Artificial Intelligence / Machine Learning"},
                {"term": "IoT", "meaning": "Internet of Things"},
                {"term": "M2M", "meaning": "Machine to Machine; 13-digit numbers in India"},
                {"term": "Edge computing", "meaning": "Processing data close to where it is created"},
                {"term": "NFC / Li-Fi", "meaning": "Near Field Communication / Light Fidelity"},
                {"term": "QKD", "meaning": "Quantum Key Distribution"},
                {"term": "TTDF", "meaning": "Telecom Technology Development Fund"}
            ],
            "quick_revision": [
                "AI predicts faults, optimises traffic and detects spam; use AI responsibly.",
                "IoT connects things; M2M needs no human; M2M SIMs have 13-digit numbers.",
                "Edge computing reduces delay by processing nearby; cloud stores data on remote servers.",
                "TTDF: R&D grants for start-ups, MSMEs, academia; 5% of DBN collections.",
                "100 5G Use Case Labs, announced in Budget 2023-24."
            ]
        },
        {
            "id": 11,
            "code": "11",
            "title": "Telecom Reforms and Spectrum Management",
            "hindi_title": "दूरसंचार सुधार और स्पेक्ट्रम प्रबंधन",
            "pages": "50-54",
            "tagline": "Spectrum ownership & bands, Telecommunications Act 2023, RoW & Cyber Security rules, policies & net neutrality.",
            "learning_goals": [
                "What spectrum is and who owns it",
                "WPC, NFAP, SACFA, auctions vs administrative assignment",
                "Low, mid and high bands and efficiency techniques",
                "The Telecommunications Act, 2023 & repealed laws",
                "RoW Rules 2024 & Telecom Cyber Security Rules 2024",
                "Policy milestones from 1999 to today",
                "Licences, trusted sources (NSDTS/NCSC) and net neutrality"
            ],
            "sections": [
                {
                    "heading": "Spectrum Ownership, Bodies & Bands",
                    "points": [
                        "Government of India is sovereign owner of spectrum; DoT manages it. WPC Wing plans/allocates frequencies and prepares NFAP (National Frequency Allocation Plan). SACFA clears tower height/location (especially near airports). DoT runs auctions & issues the National Numbering Plan.",
                        "Under Telecom Act 2023, spectrum is normally auctioned (right to use for fixed period), except First Schedule uses assigned administratively (e.g., GMPCS satellite services).",
                        "Efficiency: Frequency reuse, Guard band (unused gap between bands), Spectrum refarming (2G/3G -> 4G/5G), Spectrum sharing. Licence-exempt bands (home Wi-Fi) have no interference protection.",
                        "Bands: Low band 700 MHz (rural coverage), Mid band 3.3-3.6 GHz / band n78 (key 5G balance), High band / mmWave 26 GHz (huge capacity, short range). 4G LTE commonly uses Band 3 (1800 MHz), Band 5 (850 MHz), Band 40 (2300 MHz). Private 5G = CNPN (Captive Non-Public Networks)."
                    ]
                },
                {
                    "heading": "The Telecommunications Act, 2023 & Rules",
                    "points": [
                        "Passed Parliament on 20-21 December 2023. Section 60 repealed Indian Telegraph Act (1885) and Indian Wireless Telegraphy Act (1933); Telegraph Wires (Unlawful Possession) Act (1950) was repealed separately via Repealing and Amending Act, 2023.",
                        "Key features: Central Govt authorisation, verifiable biometric ID, DND/malware/spam protection, USOF renamed DBN, Regulatory sandboxes (Section 27), Digital by Design, Adjudicating Officer.",
                        "Serious offences: false info for SIM = up to 3 years imprisonment and/or ₹50 lakh fine; IMEI tampering punishable; unauthorised interception = cognizable & non-bailable.",
                        "RoW Rules 2024 (in force 1 January 2025): standardise timelines/charges; public property via online RoW portal; private land needs owner's prior consent & agreement. Telecom Cyber Security Rules 2024: report security incidents within 6 hours. DBN Rules: Aug 2024. (TRAI & TDSAT work under TRAI Act 1997 + 2000 amendment)."
                    ]
                },
                {
                    "heading": "Policy Milestones, Licences, Trusted Sources & Net Neutrality",
                    "points": [
                        "1999: NTP moved from fixed licence fee to revenue-sharing. April 2002: ILD opened to private players. 2018: NDCP (Connect, Propel, Secure India) + TRAI TCCCPR (blockchain DLT anti-spam). 2020: NSDTS. 2021: AGR redefined (exclude non-telecom revenue), 100% FDI automatic route, paperless e-KYC. 2023: Telecom Act.",
                        "Authorisations: UL & UL(VNO), ISP Category A, NLD/ILD, IP-I (towers/fibre). Managed via Saral Sanchar portal.",
                        "Trusted sources (NSDTS 2020): designated authority = National Cyber Security Coordinator (NCSC), supported by Trusted Telecom Portal (TTP).",
                        "Net neutrality: ISPs must treat all data equally without blocking, slowing down, or charging extra."
                    ]
                }
            ],
            "callouts": [
                {"type": "remember", "title": "6-Hour Incident Reporting", "text": "Under Telecom Cyber Security Rules, 2024, a telecom entity must report a security incident to the Government within six hours of becoming aware of it."}
            ],
            "key_terms": [
                {"term": "WPC / NFAP", "meaning": "Wireless Planning & Coordination Wing / National Frequency Allocation Plan"},
                {"term": "SACFA", "meaning": "Standing Advisory Committee on Radio Frequency Allocation"},
                {"term": "Guard band", "meaning": "Unused gap between neighbouring bands"},
                {"term": "AGR", "meaning": "Adjusted Gross Revenue"},
                {"term": "RoW", "meaning": "Right of Way"},
                {"term": "CNPN", "meaning": "Captive Non-Public Network (private 5G)"},
                {"term": "NSDTS", "meaning": "National Security Directive on Telecom Sector"}
            ],
            "quick_revision": [
                "Spectrum owned by Govt, managed by DoT; WPC prepares NFAP; auctions give right to use for a fixed period.",
                "700 MHz = coverage; 3.3-3.6 GHz (n78) = 5G mid-band; 26 GHz = mmWave capacity.",
                "Telecom Act 2023 passed 20-21 Dec 2023; Sec 60 repealed 1885 & 1933 Acts (1950 Act repealed separately); USOF -> DBN; sandboxes in Sec 27.",
                "Cyber Security Rules 2024: report incidents within 6 hours. False info for SIM: up to 3 years / ₹50 lakh.",
                "NTP 1999: revenue sharing. ILD opened 2002. NDCP 2018: Connect, Propel, Secure India. 2021: AGR reform, 100% FDI."
            ]
        },
        {
            "id": 12,
            "code": "12",
            "title": "Satellite Communications and Connectivity",
            "hindi_title": "उपग्रह संचार और कनेक्टिविटी",
            "pages": "55-57",
            "tagline": "GEO vs LEO orbits, transponders, VSAT, GPS & NavIC, GMPCS, IN-SPACe & Non-Terrestrial Networks.",
            "learning_goals": [
                "History of satellites (Sputnik 1, Aryabhata, INSAT/GSAT)",
                "How a communication satellite works (uplink, transponder, downlink)",
                "GEO vs LEO orbits and trade-offs",
                "VSAT, satellite phones and disaster restoration",
                "Satellite navigation: GPS/GNSS and NavIC",
                "GMPCS licences, IN-SPACe and NTN"
            ],
            "sections": [
                {
                    "heading": "History & How Communication Satellites Work",
                    "points": [
                        "Sputnik 1 (1957): world's first artificial satellite. Aryabhata (1975): India's first satellite. ISRO builds INSAT / GSAT satellites.",
                        "Ground station sends uplink -> satellite transponder receives, amplifies, shifts frequency, and sends downlink (different frequency to prevent interference) -> ground dish receives.",
                        "Regenerative payload processes/demodulates/switches/regenerates the signal on board."
                    ]
                },
                {
                    "heading": "GEO vs LEO & Connecting the Unconnected",
                    "points": [
                        "GEO (Geostationary Orbit): ~36,000 km (35,786 km) above equator, 24-hour orbit, appears fixed (DTH dish never moves), higher latency, few satellites cover huge area (TV/DTH, weather, VSAT).",
                        "LEO (Low Earth Orbit): ~500-2,000 km, moves quickly, much lower latency, needs constellations of thousands of satellites (satellite broadband).",
                        "VSAT (Very Small Aperture Terminal): small dish linking remote bank branches/ATMs. Satellite phones talk directly to satellites (no towers) — vital for disaster relief."
                    ]
                },
                {
                    "heading": "Navigation (GPS & NavIC), Rules & Future",
                    "points": [
                        "GNSS = general term for satellite navigation (includes GPS). Phones receive GNSS signals directly with NO SIM and NO mobile data needed.",
                        "NavIC (ISRO): India's regional navigation system covering India + ~1,500 km beyond borders.",
                        "DoT issues GMPCS licence; under Telecom Act 2023 satellite spectrum is assigned administratively (not auctioned).",
                        "IN-SPACe: single-window autonomous agency under Department of Space promoting & authorising private sector space activity.",
                        "Non-Terrestrial Networks (NTN) in 5G-Advanced & 6G integrate satellites, High-Altitude Platform Stations (HAPS), and drones with ground towers."
                    ]
                }
            ],
            "callouts": [
                {"type": "did_you_know", "title": "GPS Without SIM or Data", "text": "Even with no mobile signal, SIM, or mobile data, your phone can find its location because it receives signals directly from navigation satellites."}
            ],
            "key_terms": [
                {"term": "GEO / LEO", "meaning": "Geostationary orbit (~36,000 km) / Low Earth Orbit (~500-2,000 km)"},
                {"term": "Transponder", "meaning": "Receives, amplifies, shifts frequency and retransmits signals"},
                {"term": "Uplink / Downlink", "meaning": "Ground to satellite / Satellite to ground"},
                {"term": "VSAT", "meaning": "Very Small Aperture Terminal"},
                {"term": "GNSS / GPS", "meaning": "Global Navigation Satellite System / Global Positioning System"},
                {"term": "NavIC", "meaning": "India's regional navigation system (ISRO)"},
                {"term": "GMPCS", "meaning": "Global Mobile Personal Communication by Satellite"},
                {"term": "IN-SPACe", "meaning": "Single-window agency for private space activity"}
            ],
            "quick_revision": [
                "Sputnik 1: 1957. Aryabhata: 1975. ISRO builds GSAT; INSAT/GSAT for communication, TV & weather.",
                "GEO ≈ 36,000 km, 24-hr orbit, appears fixed, more delay. LEO ≈ 500-2,000 km, low delay, needs thousands of satellites.",
                "VSAT links remote banks & ATMs; satellite phones need no towers.",
                "GPS works without SIM or data. NavIC (ISRO) covers India + 1,500 km.",
                "DoT issues GMPCS licences; IN-SPACe authorises private space activity."
            ]
        }
    ],
    "timeline": [
        {"year": "1850", "event": "First experimental telegraph line, Kolkata to Diamond Harbour (Dr W. B. O'Shaughnessy)", "domain": 1},
        {"year": "1851", "event": "India's first telegraph line officially opened between Kolkata and Diamond Harbour", "domain": 1},
        {"year": "1869", "event": "India becomes a member of the International Telecommunication Union (ITU)", "domain": 1},
        {"year": "1876", "event": "Alexander Graham Bell invents the first practical telephone", "domain": 1},
        {"year": "1882", "event": "First telephone exchanges in India (Kolkata, Mumbai, Chennai; 1881-82)", "domain": 1},
        {"year": "1895", "event": "Jagadish Chandra Bose demonstrates wireless millimetre waves in Kolkata", "domain": 1},
        {"year": "1913-14", "event": "India's first automatic telephone exchange installed in Shimla", "domain": 1},
        {"year": "1957", "event": "Sputnik 1, the world's first artificial satellite, launched", "domain": 12},
        {"year": "1975", "event": "Aryabhata, India's first satellite, launched", "domain": 12},
        {"year": "1984", "event": "C-DOT (Centre for Development of Telematics) set up under DoT", "domain": 1},
        {"year": "1985", "event": "Posts and Telegraphs split into Department of Posts and DoT", "domain": 1},
        {"year": "1992", "event": "Government invites private cellular bids in four metros", "domain": 1},
        {"year": "1994", "event": "Cellular licences (2 per city) issued in four metros (November)", "domain": 1},
        {"year": "1995 (31 Jul)", "event": "India's first commercial mobile call (Jyoti Basu to Sukh Ram)", "domain": 1},
        {"year": "1995 (15 Aug)", "event": "VSNL launches public commercial internet services in India", "domain": 1},
        {"year": "1997", "event": "TRAI established under the TRAI Act, 1997", "domain": 1},
        {"year": "1999", "event": "National Telecom Policy 1999 shifts operators to revenue-sharing model", "domain": 11},
        {"year": "2000", "event": "BSNL formed; IT Act, 2000 enacted; TDSAT created via TRAI Act amendment", "domain": 1},
        {"year": "2002", "event": "Tata Group acquires VSNL; ILD opened to private players (April 2002)", "domain": 1},
        {"year": "2008", "event": "3G mobile service launched in India (Delhi)", "domain": 1},
        {"year": "2009", "event": "World's first commercial 4G (LTE) service launched in Stockholm", "domain": 1},
        {"year": "2011", "event": "BharatNet launched as National Optical Fibre Network (NOFN)", "domain": 9},
        {"year": "2012", "event": "India sets mobile tower EMF limits at one-tenth of ICNIRP limits", "domain": 2},
        {"year": "2013", "event": "BSNL shuts down telegram service after 160+ years", "domain": 1},
        {"year": "2014", "event": "Make in India initiative launched", "domain": 8},
        {"year": "2015", "event": "Digital India programme launched; Supreme Court strikes down Section 66A of IT Act", "domain": 3},
        {"year": "2018", "event": "Vodafone India & Idea merge (Vi); NDCP 2018 & TRAI TCCCPR 2018", "domain": 1},
        {"year": "2020", "event": "NSDTS introduces trusted sources; PM-WANI approved (December 2020)", "domain": 4},
        {"year": "2021", "event": "Prefix 0 mandatory (Jan); 5Gi accepted by ITU; Semiconductor Mission; AGR & 100% FDI reforms", "domain": 11},
        {"year": "2022 (May)", "event": "Indigenous 5G Testbed (IIT Madras-led) dedicated to the nation", "domain": 7},
        {"year": "2022 (27 Jul)", "event": "4G Saturation Project approved (~24,680 uncovered villages)", "domain": 9},
        {"year": "2022 (1 Oct)", "event": "5G services launched in India; Reliance Jio launches SA True 5G", "domain": 7},
        {"year": "2022", "event": "BBNL merged into BSNL; CERT-In mandates 180-day log retention", "domain": 9},
        {"year": "2023", "event": "Bharat 6G Vision; Amended BharatNet; DPDP Act; Telecom Act passed (20-21 Dec)", "domain": 11},
        {"year": "2024", "event": "DBN Rules (Aug); RoW Rules 2024 & Telecom Cyber Security Rules 2024", "domain": 11},
        {"year": "2025 (Jan-Feb)", "event": "BSNL runs MTNL services & RoW Rules in force (1 Jan); 5G EMF limit raised to 5 W/m² (Feb)", "domain": 2},
        {"year": "2025 (May-Nov)", "event": "FRI introduced (May); 100 Cr internet (Jun) & broadband (Nov); Swadeshi 4G (27 Sep)", "domain": 4},
        {"year": "2026 (Sep)", "event": "5G EMF limit raised to 10 W/m² (aligned with ICNIRP)", "domain": 2},
        {"year": "2030", "event": "NBM 2.0 broadband targets & Bharat 6G Vision / 10% global 6G patents target", "domain": 3}
    ],
    "helplines_and_codes": [
        {"code": "112", "category": "Helpline", "purpose": "Single emergency number: police, ambulance, fire (earlier police was 100)", "scenario": "In immediate danger or emergency"},
        {"code": "1930", "category": "Helpline", "purpose": "National cybercrime helpline for online financial fraud (call within golden hour)", "scenario": "Lost money to online/UPI/banking scam"},
        {"code": "1098", "category": "Helpline", "purpose": "CHILDLINE, free round-the-clock helpline for children in need", "scenario": "Child in need of help or protection"},
        {"code": "1909", "category": "Helpline", "purpose": "Register for DND (NCPR) and complain about spam calls/SMS", "scenario": "Receiving unsolicited spam calls or marketing SMS"},
        {"code": "1900", "category": "Short Code", "purpose": "SMS 'PORT <10-digit number>' for UPC; or 'CANCEL <number>' within 24h", "scenario": "Porting mobile number or cancelling unauthorised port request"},
        {"code": "14422", "category": "Short Code", "purpose": "SMS 'KYM <15-digit IMEI>' to verify handset genuineness & blacklist status", "scenario": "Buying a second-hand mobile phone"},
        {"code": "1963 / 1800-110-420", "category": "Helpline", "purpose": "Report incoming international calls displaying an Indian (+91) number", "scenario": "Receiving a spoofed international call with +91 caller ID"},
        {"code": "*#06#", "category": "USSD / MMI", "purpose": "Display your phone's 15-digit IMEI number(s)", "scenario": "Checking IMEI for CEIR blocking or KYM verification"},
        {"code": "*#07#", "category": "USSD / MMI", "purpose": "Display your phone's SAR (Specific Absorption Rate) value", "scenario": "Checking handset radiation absorption (India limit 1.6 W/kg)"},
        {"code": "*99#", "category": "USSD", "purpose": "UPI banking on a basic phone without internet", "scenario": "Making a UPI transaction from a feature phone offline"},
        {"code": "140", "category": "Number Series", "purpose": "Number series registered telemarketers must use for promotional calls", "scenario": "Identifying legitimate promotional telemarketing calls"},
        {"code": "*401#", "category": "Fraud Warning", "purpose": "Call forwarding code misused by scammers ('*401# + number') to hijack voice OTPs", "scenario": "Fraudster asks you to dial *401# followed by a number"},
        {"code": "3 x Power", "category": "Device Feature", "purpose": "Press power button 3 times quickly for a panic emergency call to 112", "scenario": "Triggering quick SOS on phones sold in India"}
    ],
    "portals": [
        {"portal": "sancharsaathi.gov.in", "owner": "DoT", "purpose": "Chakshu (report suspected fraud in 30 days), TAFCOP (SIMs in your name), CEIR (block lost phone), KYM, spoofed +91 reporting, wireline ISP check"},
        {"portal": "cybercrime.gov.in", "owner": "I4C (MHA)", "purpose": "National Cyber Crime Reporting Portal — report cybercrime / lost money"},
        {"portal": "tarangsanchar.gov.in", "owner": "DoT", "purpose": "View nearby mobile towers, check EMF compliance, request EMF measurement"},
        {"portal": "TRAI DND app", "owner": "TRAI", "purpose": "Register Do Not Disturb preferences and report spam"},
        {"portal": "dot.gov.in", "owner": "DoT", "purpose": "Department of Telecommunications official website"},
        {"portal": "GatiShakti Sanchar / RoW Portal", "owner": "DoT", "purpose": "Single-window Right of Way (RoW) approvals for laying fibre & towers"},
        {"portal": "Saral Sanchar", "owner": "DoT", "purpose": "Online portal for telecom licences/authorisations and registrations"},
        {"portal": "Trusted Telecom Portal (TTP)", "owner": "NCSC / DoT", "purpose": "Supports NSDTS trusted-sources verification for telecom equipment"}
    ],
    "abbreviations": [
        {"abbr": "2FA / MFA", "full": "Two-Factor / Multi-Factor Authentication"},
        {"abbr": "5G NR", "full": "5G New Radio"},
        {"abbr": "AGR", "full": "Adjusted Gross Revenue"},
        {"abbr": "AI / ML", "full": "Artificial Intelligence / Machine Learning"},
        {"abbr": "APK", "full": "Android Package Kit"},
        {"abbr": "ARPU", "full": "Average Revenue Per User"},
        {"abbr": "BBNL", "full": "Bharat Broadband Network Limited"},
        {"abbr": "BIS", "full": "Bureau of Indian Standards"},
        {"abbr": "BSNL", "full": "Bharat Sanchar Nigam Limited"},
        {"abbr": "BTS", "full": "Base Transceiver Station"},
        {"abbr": "CAF", "full": "Customer Acquisition Form"},
        {"abbr": "CANI", "full": "Chennai-Andaman & Nicobar Islands submarine cable"},
        {"abbr": "CBuD", "full": "Call Before u Dig"},
        {"abbr": "CCA", "full": "Controller of Communication Accounts"},
        {"abbr": "C-DOT", "full": "Centre for Development of Telematics"},
        {"abbr": "CEIR", "full": "Central Equipment Identity Register"},
        {"abbr": "CERT-In", "full": "Indian Computer Emergency Response Team"},
        {"abbr": "CLI", "full": "Caller Line Identification"},
        {"abbr": "CNAP", "full": "Calling Name Presentation"},
        {"abbr": "CNPN", "full": "Captive Non-Public Network"},
        {"abbr": "COW", "full": "Cell on Wheels"},
        {"abbr": "CSC", "full": "Common Services Centre"},
        {"abbr": "CSSR", "full": "Call Setup Success Rate"},
        {"abbr": "DBN", "full": "Digital Bharat Nidhi"},
        {"abbr": "DBT", "full": "Direct Benefit Transfer"},
        {"abbr": "DDoS", "full": "Distributed Denial-of-Service"},
        {"abbr": "DHCP", "full": "Dynamic Host Configuration Protocol"},
        {"abbr": "DIP", "full": "Digital Intelligence Platform"},
        {"abbr": "DLI", "full": "Design Linked Incentive"},
        {"abbr": "DLT", "full": "Distributed Ledger Technology"},
        {"abbr": "DND", "full": "Do Not Disturb"},
        {"abbr": "DNS", "full": "Domain Name System"},
        {"abbr": "DoT", "full": "Department of Telecommunications"},
        {"abbr": "DPDP", "full": "Digital Personal Data Protection (Act, 2023)"},
        {"abbr": "DTH", "full": "Direct To Home (satellite TV)"},
        {"abbr": "EDGE", "full": "Enhanced Data rates for GSM Evolution"},
        {"abbr": "eMBB", "meaning_note": "5G high-speed family", "full": "Enhanced Mobile Broadband"},
        {"abbr": "EMF", "full": "Electromagnetic Field"},
        {"abbr": "EPC", "full": "Evolved Packet Core (4G core)"},
        {"abbr": "eSIM", "full": "Embedded SIM"},
        {"abbr": "FDI", "full": "Foreign Direct Investment"},
        {"abbr": "FRI", "full": "Financial Fraud Risk Indicator"},
        {"abbr": "FTTH", "full": "Fibre To The Home"},
        {"abbr": "GEO / LEO", "full": "Geostationary Earth Orbit / Low Earth Orbit"},
        {"abbr": "GMPCS", "full": "Global Mobile Personal Communication by Satellite"},
        {"abbr": "gNB", "full": "5G base station (next-generation NodeB)"},
        {"abbr": "GNSS / GPS", "full": "Global Navigation Satellite System / Global Positioning System"},
        {"abbr": "GP", "full": "Gram Panchayat"},
        {"abbr": "GPON", "full": "Gigabit Passive Optical Network"},
        {"abbr": "GPRS", "full": "General Packet Radio Service"},
        {"abbr": "GSM", "full": "Global System for Mobile Communications"},
        {"abbr": "HAPS", "full": "High-Altitude Platform Station"},
        {"abbr": "HLR / VLR", "full": "Home / Visitor Location Register"},
        {"abbr": "HTTPS", "full": "Hypertext Transfer Protocol Secure"},
        {"abbr": "I4C", "full": "Indian Cyber Crime Coordination Centre"},
        {"abbr": "ICNIRP", "full": "International Commission on Non-Ionizing Radiation Protection"},
        {"abbr": "ICR", "full": "Intra-Circle Roaming"},
        {"abbr": "ILD / NLD", "full": "International / National Long Distance"},
        {"abbr": "IMC", "full": "India Mobile Congress"},
        {"abbr": "IMEI", "full": "International Mobile Equipment Identity"},
        {"abbr": "IMSI", "full": "International Mobile Subscriber Identity"},
        {"abbr": "IoT", "full": "Internet of Things"},
        {"abbr": "IP-I", "full": "Infrastructure Provider (Category I)"},
        {"abbr": "ISAC", "full": "Integrated Sensing and Communication"},
        {"abbr": "ISD / STD", "full": "International / Subscriber Trunk Dialling"},
        {"abbr": "ISP", "full": "Internet Service Provider"},
        {"abbr": "ITU", "full": "International Telecommunication Union"},
        {"abbr": "IVR", "full": "Interactive Voice Response"},
        {"abbr": "IXP", "full": "Internet Exchange Point"},
        {"abbr": "KLI", "full": "Kochi-Lakshadweep Islands submarine cable"},
        {"abbr": "KYC / KYM", "full": "Know Your Customer / Know Your Mobile"},
        {"abbr": "LSA", "full": "Licensed Service Area"},
        {"abbr": "LTE", "full": "Long Term Evolution"},
        {"abbr": "M2M", "full": "Machine to Machine"},
        {"abbr": "MIMO", "full": "Multiple Input Multiple Output"},
        {"abbr": "mMTC", "full": "Massive Machine-Type Communication"},
        {"abbr": "MMS / SMS", "full": "Multimedia / Short Message Service"},
        {"abbr": "MNP", "full": "Mobile Number Portability"},
        {"abbr": "MTCTE", "full": "Mandatory Testing and Certification of Telecom Equipment"},
        {"abbr": "MTNL", "full": "Mahanagar Telephone Nigam Limited"},
        {"abbr": "NavIC", "full": "Navigation with Indian Constellation"},
        {"abbr": "NAT", "full": "Network Address Translation"},
        {"abbr": "NBM", "full": "National Broadband Mission"},
        {"abbr": "NCCS", "full": "National Centre for Communication Security"},
        {"abbr": "NCIIPC", "full": "National Critical Information Infrastructure Protection Centre"},
        {"abbr": "NDCP", "full": "National Digital Communications Policy (2018)"},
        {"abbr": "NFAP", "full": "National Frequency Allocation Plan"},
        {"abbr": "NFC", "full": "Near Field Communication"},
        {"abbr": "NOFN", "full": "National Optical Fibre Network"},
        {"abbr": "NPCI", "full": "National Payments Corporation of India"},
        {"abbr": "NSA / SA", "full": "Non-Standalone / Standalone (5G)"},
        {"abbr": "NSDTS", "full": "National Security Directive on Telecom Sector"},
        {"abbr": "NTN", "full": "Non-Terrestrial Network"},
        {"abbr": "OEM", "full": "Original Equipment Manufacturer"},
        {"abbr": "OFC", "full": "Optical Fibre Cable"},
        {"abbr": "ONT", "full": "Optical Network Terminal"},
        {"abbr": "OPGW", "full": "Optical Ground Wire"},
        {"abbr": "OTP", "full": "One Time Password"},
        {"abbr": "OTT", "full": "Over-The-Top (services)"},
        {"abbr": "PCO", "full": "Public Call Office"},
        {"abbr": "PDO / PDOA", "full": "Public Data Office / PDO Aggregator"},
        {"abbr": "PLI", "full": "Production Linked Incentive"},
        {"abbr": "PLMN", "full": "Public Land Mobile Network"},
        {"abbr": "PM-WANI", "full": "Prime Minister Wi-Fi Access Network Interface"},
        {"abbr": "PoE", "full": "Power over Ethernet"},
        {"abbr": "PoI / PoA", "full": "Proof of Identity / Proof of Address"},
        {"abbr": "QKD", "full": "Quantum Key Distribution"},
        {"abbr": "QoS", "meaning_note": "", "full": "Quality of Service"},
        {"abbr": "RAN", "full": "Radio Access Network"},
        {"abbr": "RF", "full": "Radio Frequency"},
        {"abbr": "RoW", "full": "Right of Way"},
        {"abbr": "RSRP", "full": "Reference Signal Received Power"},
        {"abbr": "SACFA", "full": "Standing Advisory Committee on Radio Frequency Allocation"},
        {"abbr": "SAR", "full": "Specific Absorption Rate"},
        {"abbr": "SBA", "full": "Service-Based Architecture"},
        {"abbr": "SIM", "full": "Subscriber Identity Module"},
        {"abbr": "TAFCOP", "full": "Telecom Analytics for Fraud management and Consumer Protection"},
        {"abbr": "TCCCPR", "full": "Telecom Commercial Communications Customer Preference Regulations"},
        {"abbr": "TCIL", "full": "Telecommunications Consultants India Limited"},
        {"abbr": "TCP", "full": "Transmission Control Protocol"},
        {"abbr": "TDSAT", "full": "Telecom Disputes Settlement and Appellate Tribunal"},
        {"abbr": "TEC", "full": "Telecommunication Engineering Centre"},
        {"abbr": "TERM", "full": "Telecom Enforcement, Resource and Monitoring"},
        {"abbr": "TRAI", "full": "Telecom Regulatory Authority of India"},
        {"abbr": "TSDSI", "full": "Telecommunications Standards Development Society, India"},
        {"abbr": "TSP", "full": "Telecom Service Provider"},
        {"abbr": "TTDF", "full": "Telecom Technology Development Fund"},
        {"abbr": "UCC", "full": "Unsolicited Commercial Communication"},
        {"abbr": "UIDAI", "full": "Unique Identification Authority of India"},
        {"abbr": "UPC", "full": "Unique Porting Code"},
        {"abbr": "UPI", "full": "Unified Payments Interface"},
        {"abbr": "URL", "full": "Uniform Resource Locator"},
        {"abbr": "URLLC", "full": "Ultra-Reliable Low-Latency Communication"},
        {"abbr": "USOF", "full": "Universal Service Obligation Fund"},
        {"abbr": "VNO", "full": "Virtual Network Operator"},
        {"abbr": "VoLTE / VoNR", "full": "Voice over LTE / Voice over New Radio"},
        {"abbr": "VoWiFi", "full": "Voice over Wi-Fi (Wi-Fi Calling)"},
        {"abbr": "VPN", "full": "Virtual Private Network"},
        {"abbr": "VSAT", "full": "Very Small Aperture Terminal"},
        {"abbr": "VSNL", "full": "Videsh Sanchar Nigam Limited"},
        {"abbr": "WPC", "full": "Wireless Planning and Coordination (Wing)"}
    ]
}

out_path = DATA_DIR / "knowledge_base.json"
out_path.write_text(json.dumps(knowledge_base, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Wrote {out_path} ({len(knowledge_base['domains'])} domains, {len(knowledge_base['abbreviations'])} abbreviations, {len(knowledge_base['timeline'])} timeline entries)")
