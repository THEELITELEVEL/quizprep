import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
WEB_DIR = ROOT / "web"
WEB_DIR.mkdir(parents=True, exist_ok=True)

kb = json.loads((DATA_DIR / "knowledge_base.json").read_text(encoding="utf-8"))

# Hand-crafted, 100% PDF-grounded MCQ bank covering all 12 domains + Appendices A & B
questions = [
    # Competition & General
    {
        "id": "q_comp_1",
        "domain": 0,
        "page": "1-2",
        "difficulty": "core",
        "question": "Which classes are eligible to participate in the All-India National-Level Quiz Competition on the Telecom Sector in India?",
        "options": ["Classes 6 to 8", "Classes 9 to 12", "Classes 11 to 12 only", "Undergraduate students"],
        "answerIndex": 1,
        "explanation": "The Information Booklet (pages 1-2) specifies the competition is for students of Classes 9 to 12."
    },
    {
        "id": "q_comp_2",
        "domain": 0,
        "page": "2",
        "difficulty": "core",
        "question": "How many teams are shortlisted in Round 3 (Zonal level) for the National-level Grand Finale?",
        "options": ["4 teams", "6 teams", "10 teams", "12 teams"],
        "answerIndex": 1,
        "explanation": "Round 3 (Zonal level) shortlists six teams, which then meet in Round 4 (National level Grand Finale) at Dr. Ambedkar International Centre, New Delhi."
    },
    # Domain 1: History
    {
        "id": "q_d1_1",
        "domain": 1,
        "page": "5",
        "difficulty": "core",
        "question": "From which two languages is the word 'telecommunication' derived?",
        "options": ["Latin 'tele' and Greek 'communicare'", "Greek 'tele' (far) and Latin 'communicare' (to share)", "Sanskrit 'tele' and Greek 'commune'", "French 'tele' and Latin 'communis'"],
        "answerIndex": 1,
        "explanation": "'Telecommunication' comes from the Greek 'tele' (far) and the Latin 'communicare' (to share)."
    },
    {
        "id": "q_d1_2",
        "domain": 1,
        "page": "5",
        "difficulty": "tricky",
        "question": "Why was the Morse distress signal SOS (three dots, three dashes, three dots) chosen?",
        "options": ["As an abbreviation for 'Save Our Souls'", "As an abbreviation for 'Save Our Ship'", "Because the pattern is short, unbroken and impossible to mistake even through heavy noise", "Because Samuel Morse's initials were S.O.S."],
        "answerIndex": 2,
        "explanation": "SOS does not stand for 'Save Our Souls'; it was chosen because its Morse pattern is short, unbroken and unmistakable even through heavy noise."
    },
    {
        "id": "q_d1_3",
        "domain": 1,
        "page": "5,7",
        "difficulty": "core",
        "question": "Who set up India's first telegraph line between Kolkata and Diamond Harbour (1850/1851)?",
        "options": ["Alexander Graham Bell", "Dr William Brooke O'Shaughnessy", "Sam Pitroda", "Jagadish Chandra Bose"],
        "answerIndex": 1,
        "explanation": "Dr William Brooke O'Shaughnessy, an Irish-born physician and scientist, set up the first telegraph line between Kolkata and Diamond Harbour."
    },
    {
        "id": "q_d1_4",
        "domain": 1,
        "page": "5,7",
        "difficulty": "core",
        "question": "In which year was the telegram service finally shut down in India by BSNL?",
        "options": ["2008", "2011", "2013", "2015"],
        "answerIndex": 2,
        "explanation": "After staying in use for more than 160 years, the telegram was shut down by BSNL in 2013."
    },
    {
        "id": "q_d1_5",
        "domain": 1,
        "page": "6",
        "difficulty": "core",
        "question": "Where was India's first automatic telephone exchange installed in 1913-14?",
        "options": ["Kolkata", "Mumbai", "Shimla", "Kanpur"],
        "answerIndex": 2,
        "explanation": "India's first telephone exchanges opened in Kolkata, Mumbai and Chennai (1881-82), while the first automatic telephone exchange was installed in Shimla in 1913-14."
    },
    {
        "id": "q_d1_6",
        "domain": 1,
        "page": "6",
        "difficulty": "core",
        "question": "Between which two cities was the first STD (Subscriber Trunk Dialling) facility in India started?",
        "options": ["Delhi and Mumbai", "Kolkata and Diamond Harbour", "Lucknow and Kanpur", "Chennai and Bengaluru"],
        "answerIndex": 2,
        "explanation": "The first STD facility in India was started between Lucknow and Kanpur."
    },
    {
        "id": "q_d1_7",
        "domain": 1,
        "page": "6,8",
        "difficulty": "core",
        "question": "Since January 2021, calls from a landline to a mobile number in India must be prefixed with which digit?",
        "options": ["9", "0", "1", "+"],
        "answerIndex": 1,
        "explanation": "Since January 2021, calls from a landline to a mobile number must be prefixed with 0."
    },
    {
        "id": "q_d1_8",
        "domain": 1,
        "page": "6",
        "difficulty": "core",
        "question": "In 1895, which Indian physicist demonstrated wireless transmission of millimetre waves in Kolkata before Marconi's commercial patent?",
        "options": ["C. V. Raman", "Jagadish Chandra Bose", "Homi Bhabha", "Satyendra Nath Bose"],
        "answerIndex": 1,
        "explanation": "Jagadish Chandra Bose demonstrated wireless millimetre waves in Kolkata in 1895; today millimetre waves are used in 5G."
    },
    {
        "id": "q_d1_9",
        "domain": 1,
        "page": "6,7",
        "difficulty": "tricky",
        "question": "Since which year has India been a member of the International Telecommunication Union (ITU)?",
        "options": ["1869", "1885", "1947", "1950"],
        "answerIndex": 0,
        "explanation": "India has been a member of the ITU since 1869."
    },
    {
        "id": "q_d1_10",
        "domain": 1,
        "page": "6",
        "difficulty": "core",
        "question": "Who is known as the 'Father of the Indian Telecom Revolution' for leading C-DOT in 1984?",
        "options": ["Sukh Ram", "Sam Pitroda", "Dr W. B. O'Shaughnessy", "J. C. Bose"],
        "answerIndex": 1,
        "explanation": "Sam Pitroda led C-DOT (set up in 1984) and is known as the 'Father of the Indian Telecom Revolution'."
    },
    {
        "id": "q_d1_11",
        "domain": 1,
        "page": "7,9",
        "difficulty": "core",
        "question": "On 31 July 1995, India's first commercial mobile phone call was made between:",
        "options": ["Sam Pitroda and Rajiv Gandhi", "Jyoti Basu (Kolkata) and Sukh Ram (New Delhi)", "Atal Bihari Vajpayee and Jyoti Basu", "Sukh Ram and Dr W. B. O'Shaughnessy"],
        "answerIndex": 1,
        "explanation": "Jyoti Basu (CM of West Bengal, Writers' Building, Kolkata) called Sukh Ram (Union Minister of Communications, Sanchar Bhawan, New Delhi) on 31 July 1995."
    },
    {
        "id": "q_d1_12",
        "domain": 1,
        "page": "7",
        "difficulty": "core",
        "question": "Which company introduced commercial public internet services in India on 15 August 1995?",
        "options": ["BSNL", "MTNL", "VSNL", "TRAI"],
        "answerIndex": 2,
        "explanation": "VSNL (Videsh Sanchar Nigam Limited) launched commercial internet on 15 August 1995 and was acquired by the Tata Group in 2002."
    },
    {
        "id": "q_d1_13",
        "domain": 1,
        "page": "8",
        "difficulty": "core",
        "question": "Which mobile generation introduced digital voice, SMS, and the GSM standard?",
        "options": ["1G", "2G", "3G", "4G"],
        "answerIndex": 1,
        "explanation": "1G was analog voice-only; 2G made voice digital and introduced SMS and GSM."
    },
    {
        "id": "q_d1_14",
        "domain": 1,
        "page": "8",
        "difficulty": "tricky",
        "question": "What were the ITU's IMT-2000 3G speed targets for stationary and moving users?",
        "options": ["171 kbps stationary / 64 kbps moving", "2 Mbps stationary / 384 kbps moving", "20 Gbps stationary / 1 Gbps moving", "100 Mbps stationary / 10 Mbps moving"],
        "answerIndex": 1,
        "explanation": "IMT-2000 set 3G targets of about 2 Mbps for stationary users and 384 kbps for moving users (GPRS 2.5G peak was ~171 kbps)."
    },
    {
        "id": "q_d1_15",
        "domain": 1,
        "page": "8-9",
        "difficulty": "core",
        "question": "In a classic GSM network, which database stores your permanent subscriber record with your operator?",
        "options": ["VLR (Visitor Location Register)", "HLR (Home Location Register)", "MSC (Mobile Switching Centre)", "EPC (Evolved Packet Core)"],
        "answerIndex": 1,
        "explanation": "HLR stores permanent subscriber data; VLR temporarily holds visiting subscriber info; MSC routes calls."
    },

    # Domain 2: DoT & General Awareness
    {
        "id": "q_d2_1",
        "domain": 2,
        "page": "10",
        "difficulty": "core",
        "question": "Under the Constitution of India, telecommunications falls under which list?",
        "options": ["State List", "Concurrent List", "Union List", "Residuary List"],
        "answerIndex": 2,
        "explanation": "Telecommunications is in the Union List, meaning the Central Government makes laws and policies for it."
    },
    {
        "id": "q_d2_2",
        "domain": 2,
        "page": "10",
        "difficulty": "tricky",
        "question": "Who issues licences for television broadcasting in India?",
        "options": ["Department of Telecommunications (DoT)", "TRAI", "Ministry of Information and Broadcasting (MIB)", "TDSAT"],
        "answerIndex": 2,
        "explanation": "Television broadcasting licences are issued by the Ministry of Information and Broadcasting (MIB), not DoT."
    },
    {
        "id": "q_d2_3",
        "domain": 2,
        "page": "10",
        "difficulty": "core",
        "question": "Into how many Licensed Service Areas (LSAs) is India divided by DoT?",
        "options": ["18", "22", "28", "36"],
        "answerIndex": 1,
        "explanation": "India is divided into 22 LSAs. DoT's LSA field units were earlier called TERM cells (and before that VTM cells)."
    },
    {
        "id": "q_d2_4",
        "domain": 2,
        "page": "11",
        "difficulty": "core",
        "question": "Which body settles disputes between the licensor, licensees, service providers, and consumers in Indian telecom?",
        "options": ["TRAI", "TEC", "TDSAT", "TCIL"],
        "answerIndex": 2,
        "explanation": "TDSAT (Telecom Disputes Settlement and Appellate Tribunal) settles disputes and hears appeals."
    },
    {
        "id": "q_d2_5",
        "domain": 2,
        "page": "11",
        "difficulty": "core",
        "question": "Where is the ITU headquartered, and on what date is World Telecommunication and Information Society Day celebrated?",
        "options": ["New York; 1 October", "Geneva; 17 May", "Paris; 15 August", "London; 24 October"],
        "answerIndex": 1,
        "explanation": "ITU is headquartered in Geneva, and World Telecommunication and Information Society Day is celebrated every year on 17 May."
    },
    {
        "id": "q_d2_6",
        "domain": 2,
        "page": "11",
        "difficulty": "tricky",
        "question": "Since 1 January 2025, which operator has been running MTNL's services in Delhi and Mumbai?",
        "options": ["Reliance Jio", "Bharti Airtel", "BSNL", "TCIL"],
        "answerIndex": 2,
        "explanation": "BSNL has been running MTNL's services in Delhi and Mumbai since 1 January 2025."
    },
    {
        "id": "q_d2_7",
        "domain": 2,
        "page": "12",
        "difficulty": "core",
        "question": "What is the process of transferring an active call from one cell to the next without cutting it as you move?",
        "options": ["Roaming", "Handover", "Refarming", "Switching"],
        "answerIndex": 1,
        "explanation": "Handover passes a live call from one cell/BTS to the next without disconnection."
    },
    {
        "id": "q_d2_8",
        "domain": 2,
        "page": "12",
        "difficulty": "core",
        "question": "Why does your phone battery drain faster inside a lift or basement with weak signal?",
        "options": ["Cold air reduces battery capacity", "The phone transmits at higher power and keeps searching for a tower", "Tower antennas pull power via induction", "Wi-Fi turns off automatically"],
        "answerIndex": 1,
        "explanation": "In poor signal areas, the phone transmits at higher power and keeps searching for a tower, draining the battery faster."
    },
    {
        "id": "q_d2_9",
        "domain": 2,
        "page": "13",
        "difficulty": "tricky",
        "question": "Which of the following is NOT an electromagnetic wave?",
        "options": ["Radio waves", "Wi-Fi signals", "Sound waves", "FM radio broadcasts"],
        "answerIndex": 2,
        "explanation": "Sound is NOT an electromagnetic wave; it needs air or another physical medium to travel, whereas radio waves travel at the speed of light."
    },
    {
        "id": "q_d2_10",
        "domain": 2,
        "page": "14",
        "difficulty": "tricky",
        "question": "India's 5G base station EMF exposure limits were revised from 1 W/m² to what levels in Feb 2025 and Sep 2026?",
        "options": ["2 W/m² and 4 W/m²", "5 W/m² (Feb 2025) and 10 W/m² (Sep 2026)", "10 W/m² and 20 W/m²", "1.6 W/kg and 2.0 W/kg"],
        "answerIndex": 1,
        "explanation": "India's 5G base station EMF limits were raised from 1 to 5 W/m² in February 2025 and to 10 W/m² from September 2026, aligning with ICNIRP limits."
    },
    {
        "id": "q_d2_11",
        "domain": 2,
        "page": "14",
        "difficulty": "core",
        "question": "Which DoT portal lets citizens check nearby mobile towers, verify EMF compliance, and request an EMF measurement?",
        "options": ["Sanchar Saathi", "Tarang Sanchar", "Saral Sanchar", "GatiShakti Sanchar"],
        "answerIndex": 1,
        "explanation": "DoT's Tarang Sanchar portal (tarangsanchar.gov.in) shows nearby mobile towers and EMF compliance."
    },
    {
        "id": "q_d2_12",
        "domain": 2,
        "page": "14",
        "difficulty": "core",
        "question": "Why is Cell Broadcast more reliable than normal SMS during a disaster?",
        "options": ["It uses satellite phones only", "It is one-to-many to all compatible phones in an area without needing numbers and avoids congestion", "It charges extra priority fee", "It works only on landlines"],
        "answerIndex": 1,
        "explanation": "Cell Broadcast is one-to-many without needing phone numbers, so it isn't delayed by network congestion like regular SMS."
    },

    # Domain 3: Digital India & Telecom Infrastructure
    {
        "id": "q_d3_1",
        "domain": 3,
        "page": "16",
        "difficulty": "core",
        "question": "Which of these is NOT one of the three vision areas of the Digital India programme (2015)?",
        "options": ["Digital infrastructure as a core utility", "Governance and services on demand", "Digital empowerment of citizens", "Free smartphones for every household"],
        "answerIndex": 3,
        "explanation": "The three vision areas are digital infrastructure as a core utility, governance & services on demand, and digital empowerment of citizens."
    },
    {
        "id": "q_d3_2",
        "domain": 3,
        "page": "17",
        "difficulty": "core",
        "question": "By what optical principle does light stay inside an Optical Fibre Cable (OFC)?",
        "options": ["Refraction", "Diffraction", "Total internal reflection", "Polarisation"],
        "answerIndex": 2,
        "explanation": "Light stays inside the core of an optical fibre because of total internal reflection."
    },
    {
        "id": "q_d3_3",
        "domain": 3,
        "page": "17",
        "difficulty": "core",
        "question": "Approximately what percentage of India's international internet and voice traffic is carried by submarine optical fibre cables?",
        "options": ["About 25%", "About 50%", "Over 95%", "About 10% (most goes by satellite)"],
        "answerIndex": 2,
        "explanation": "Submarine (undersea) optical fibre cables carry over 95% of India's international internet and voice traffic."
    },
    {
        "id": "q_d3_4",
        "domain": 3,
        "page": "17",
        "difficulty": "tricky",
        "question": "Which five Indian cities currently host India's international submarine cable landing stations (with Mumbai as main hub)?",
        "options": ["Mumbai, Delhi, Kolkata, Chennai, Hyderabad", "Mumbai, Chennai, Kochi, Tuticorin, Thiruvananthapuram", "Mumbai, Goa, Mangalore, Chennai, Visakhapatnam", "Chennai, Kochi, Puducherry, Surat, Mumbai"],
        "answerIndex": 1,
        "explanation": "India's international cables land in Mumbai, Chennai, Kochi, Tuticorin and Thiruvananthapuram (with I-2SEA planned at Machilipatnam & South Chennai)."
    },
    {
        "id": "q_d3_5",
        "domain": 3,
        "page": "17",
        "difficulty": "core",
        "question": "What is 'dark fibre'?",
        "options": ["Damaged optical fibre", "Fibre laid underground specifically for military encryption", "Optical fibre that has been laid but is not yet in use", "Copper cable wrapped in black insulation"],
        "answerIndex": 2,
        "explanation": "Dark fibre is optical fibre that has already been laid but is not currently lit / in use."
    },
    {
        "id": "q_d3_6",
        "domain": 3,
        "page": "17",
        "difficulty": "core",
        "question": "What connects a mobile tower to the core network?",
        "options": ["RAN (Radio Access Network)", "Backhaul (optical fibre or microwave radio)", "CDN", "DHCP"],
        "answerIndex": 1,
        "explanation": "Phone-to-tower is RAN; tower-to-core is backhaul (usually optical fibre or microwave radio)."
    },
    {
        "id": "q_d3_7",
        "domain": 3,
        "page": "18",
        "difficulty": "core",
        "question": "How many bits are in an IPv4 address versus an IPv6 address?",
        "options": ["IPv4 = 16 bits, IPv6 = 64 bits", "IPv4 = 32 bits, IPv6 = 128 bits", "IPv4 = 64 bits, IPv6 = 256 bits", "IPv4 = 8 bits, IPv6 = 32 bits"],
        "answerIndex": 1,
        "explanation": "IPv4 addresses have 32 bits; IPv6 addresses have 128 bits to support billions of new devices including IoT."
    },
    {
        "id": "q_d3_8",
        "domain": 3,
        "page": "18",
        "difficulty": "core",
        "question": "Which system translates human-friendly domain names like dot.gov.in into numerical IP addresses?",
        "options": ["DHCP", "NAT", "DNS", "ICANN"],
        "answerIndex": 2,
        "explanation": "DNS (Domain Name System) translates domain names into IP addresses."
    },
    {
        "id": "q_d3_9",
        "domain": 3,
        "page": "18-19",
        "difficulty": "core",
        "question": "At a download speed of 100 Mbps, what is the equivalent speed in megabytes per second (MB/s)?",
        "options": ["100 MB/s", "50 MB/s", "12.5 MB/s", "8 MB/s"],
        "answerIndex": 2,
        "explanation": "1 byte = 8 bits, so 100 Mbps divided by 8 = 12.5 MB per second."
    },
    {
        "id": "q_d3_10",
        "domain": 3,
        "page": "19",
        "difficulty": "tricky",
        "question": "Under National Broadband Mission (NBM) 2.0 targets for 2030, what is the target percentage of mobile towers powered by sustainable energy?",
        "options": ["10%", "30%", "50%", "90%"],
        "answerIndex": 1,
        "explanation": "NBM 2.0 2030 targets: 2.70 lakh villages on OFC (95% uptime), 90% anchor institutions, >=100 Mbps fixed broadband, and 30% towers on sustainable energy."
    },

    # Domain 4: National Initiatives & Achievements
    {
        "id": "q_d4_1",
        "domain": 4,
        "page": "21",
        "difficulty": "core",
        "question": "In which year did India's total internet connections (June) and broadband connections (November) cross 100 crore (1 billion)?",
        "options": ["2022", "2023", "2024", "2025"],
        "answerIndex": 3,
        "explanation": "According to TRAI data, India's total internet connections crossed 100 crore in June 2025, and broadband alone crossed 100 crore in November 2025."
    },
    {
        "id": "q_d4_2",
        "domain": 4,
        "page": "21",
        "difficulty": "core",
        "question": "Which USSD code lets you use UPI banking on a basic phone without internet?",
        "options": ["*#06#", "*99#", "*#07#", "*401#"],
        "answerIndex": 1,
        "explanation": "Dialling *99# from your registered number lets you use UPI banking on a basic phone without internet."
    },
    {
        "id": "q_d4_3",
        "domain": 4,
        "page": "22",
        "difficulty": "core",
        "question": "What does the JAM trinity stand for?",
        "options": ["Jio, Airtel, MTNL", "Jan Dhan bank accounts, Aadhaar, Mobile phones", "Janata Access Mission", "Jansankhya, Awas, Mobile"],
        "answerIndex": 1,
        "explanation": "JAM = Jan Dhan bank accounts, Aadhaar (UIDAI), and Mobile phones, enabling Direct Benefit Transfer (DBT)."
    },
    {
        "id": "q_d4_4",
        "domain": 4,
        "page": "22",
        "difficulty": "tricky",
        "question": "In PM-WANI (2020), who maintains the Central Registry of all PDOs, PDOAs, and App Providers?",
        "options": ["TRAI", "BSNL", "C-DOT", "NIC"],
        "answerIndex": 2,
        "explanation": "Under PM-WANI, Public Data Offices (PDOs) need no licence or fee, PDOAs aggregate them, and the Central Registry is maintained by C-DOT."
    },
    {
        "id": "q_d4_5",
        "domain": 4,
        "page": "22",
        "difficulty": "core",
        "question": "What is the purpose of the Call Before u Dig (CBuD) app?",
        "options": ["To locate nearby Wi-Fi hotspots", "To alert owners of underground utilities (fibre, gas, water) before excavation", "To report cyber fraud", "To measure mobile tower radiation"],
        "answerIndex": 1,
        "explanation": "CBuD alerts owners of underground utility assets before digging/excavation to prevent accidental cuts."
    },
    {
        "id": "q_d4_6",
        "domain": 4,
        "page": "22",
        "difficulty": "core",
        "question": "Which organisation is associated with the SACHET location-specific disaster alert initiative?",
        "options": ["ISRO", "NDMA (National Disaster Management Authority)", "NPCI", "TRAI"],
        "answerIndex": 1,
        "explanation": "SACHET is associated with NDMA to send location-specific disaster alerts to phones."
    },
    {
        "id": "q_d4_7",
        "domain": 4,
        "page": "23",
        "difficulty": "core",
        "question": "Which three shared building blocks are cited as key parts of India Stack?",
        "options": ["BSNL, MTNL, VSNL", "Aadhaar, UPI, DigiLocker", "5G, 6G, BharatNet", "TRAI, TDSAT, TEC"],
        "answerIndex": 1,
        "explanation": "India Stack is India's open digital public infrastructure with shared building blocks like Aadhaar (identity), UPI (payments), and DigiLocker (documents)."
    },

    # Domain 5: Secure Usage of Mobile Devices
    {
        "id": "q_d5_1",
        "domain": 5,
        "page": "24",
        "difficulty": "core",
        "question": "How many digits are in a standard IMEI number, and which code displays it on your phone?",
        "options": ["10 digits; *#07#", "13 digits; *99#", "15 digits; *#06#", "12 digits; *#00#"],
        "answerIndex": 2,
        "explanation": "Every IMEI has 15 digits (dual-SIM phones have two IMEIs) and can be checked by dialling *#06#."
    },
    {
        "id": "q_d5_2",
        "domain": 5,
        "page": "24",
        "difficulty": "tricky",
        "question": "What is the difference between IMEI and IMSI?",
        "options": ["IMEI identifies the subscriber; IMSI identifies the handset", "IMEI identifies the handset; IMSI (in the SIM) identifies the subscriber", "Both are stored inside the battery", "Both change whenever you switch Wi-Fi"],
        "answerIndex": 1,
        "explanation": "IMEI identifies the physical handset; IMSI (stored in the SIM) identifies the subscriber."
    },
    {
        "id": "q_d5_3",
        "domain": 5,
        "page": "24-26",
        "difficulty": "core",
        "question": "If your phone is lost or stolen, what should be your very first step?",
        "options": ["Wait a week to see if someone returns it", "Call your telecom provider immediately to block the SIM and request a duplicate", "Post your IMEI on social media", "Buy a new charger"],
        "answerIndex": 1,
        "explanation": "Even if locked, a thief can put your SIM in another phone to receive SMS OTPs — block the SIM immediately, then file a police complaint and block via CEIR."
    },
    {
        "id": "q_d5_4",
        "domain": 5,
        "page": "25",
        "difficulty": "core",
        "question": "Before buying a second-hand phone, to which short code should you SMS 'KYM <15-digit IMEI>'?",
        "options": ["1900", "1909", "14422", "1930"],
        "answerIndex": 2,
        "explanation": "Send 'KYM <15-digit IMEI>' to 14422 (or use KYM on Sanchar Saathi) to verify if the IMEI is genuine and not reported lost/stolen."
    },
    {
        "id": "q_d5_5",
        "domain": 5,
        "page": "26",
        "difficulty": "core",
        "question": "What is 'juice jacking'?",
        "options": ["Overcharging a phone battery", "Data theft or malware installation via a compromised public USB charging port", "Using a fake UPI QR code", "Intercepting satellite TV signals"],
        "answerIndex": 1,
        "explanation": "Juice jacking occurs when a tampered public USB charging port steals data or installs malware while charging."
    },
    {
        "id": "q_d5_6",
        "domain": 5,
        "page": "26",
        "difficulty": "tricky",
        "question": "Why should you be careful sending original photo files to strangers?",
        "options": ["They automatically reveal your bank PIN", "They carry hidden EXIF metadata that can include exact GPS coordinates and phone model", "They consume your SIM balance", "They convert automatically to .apk files"],
        "answerIndex": 1,
        "explanation": "Photo files carry hidden EXIF metadata, which can include exact GPS coordinates and the device model."
    },
    {
        "id": "q_d5_7",
        "domain": 5,
        "page": "27",
        "difficulty": "core",
        "question": "What is India's handset SAR (Specific Absorption Rate) limit, and which code checks your phone's SAR?",
        "options": ["5 W/kg; *#06#", "1.6 W/kg averaged over 1 gram of tissue; *#07#", "10 W/m²; *99#", "2.0 W/kg over 100 grams; 112"],
        "answerIndex": 1,
        "explanation": "India's handset SAR limit is 1.6 W/kg averaged over 1 gram of tissue; dial *#07# to check your phone's SAR value."
    },
    {
        "id": "q_d5_8",
        "domain": 5,
        "page": "27",
        "difficulty": "core",
        "question": "How is the panic button triggered on phones sold in India to call 112?",
        "options": ["Hold volume down for 10 seconds", "Press the power button three times quickly", "Dial *99# twice", "Shake the phone vigorously"],
        "answerIndex": 1,
        "explanation": "Pressing the power button three times quickly triggers an emergency panic call to 112."
    },

    # Domain 6: Consumer Protection & Cybersecurity
    {
        "id": "q_d6_1",
        "domain": 6,
        "page": "28",
        "difficulty": "core",
        "question": "What is the difference between smishing and vishing?",
        "options": ["Smishing is via voice calls; vishing is via email", "Smishing is phishing via SMS text messages; vishing is phishing via voice calls", "Smishing is fake websites; vishing is malware", "Both mean look-alike domain names"],
        "answerIndex": 1,
        "explanation": "Smishing = phishing via SMS; Vishing = phishing via voice calls; Typosquatting = look-alike web addresses."
    },
    {
        "id": "q_d6_2",
        "domain": 6,
        "page": "29",
        "difficulty": "core",
        "question": "Scammers trick victims into dialling *401# followed by a number. What does this do?",
        "options": ["Blocks spam calls", "Forwards all incoming calls (including voice OTPs) to the fraudster", "Upgrades a 4G SIM to 5G", "Checks your IMEI"],
        "answerIndex": 1,
        "explanation": "*401# followed by a number activates call forwarding to the fraudster's number, letting them receive voice OTP calls."
    },
    {
        "id": "q_d6_3",
        "domain": 6,
        "page": "29-30",
        "difficulty": "core",
        "question": "Within how many days can suspected fraud communication (even if no money was lost) be reported on Chakshu?",
        "options": ["Within 24 hours", "Within 7 days", "Within the last 30 days", "Within 90 days"],
        "answerIndex": 2,
        "explanation": "Chakshu on Sanchar Saathi lets citizens report suspected fraud communications received within the last 30 days."
    },
    {
        "id": "q_d6_4",
        "domain": 6,
        "page": "30",
        "difficulty": "tricky",
        "question": "Which body introduced the Financial Fraud Risk Indicator (FRI) in May 2025 as part of the Digital Intelligence Platform?",
        "options": ["RBI", "TRAI", "DoT (Department of Telecommunications)", "SEBI"],
        "answerIndex": 2,
        "explanation": "The booklet specifically notes: FRI is DoT's initiative (introduced May 2025), NOT RBI's. It classifies mobile numbers as Medium, High, or Very High risk."
    },
    {
        "id": "q_d6_5",
        "domain": 6,
        "page": "30",
        "difficulty": "core",
        "question": "What does DoT's AI/ML tool ASTR do?",
        "options": ["Measures tower EMF radiation", "Detects and weeds out mobile connections taken on fraudulent documents", "Allocates 5G spectrum", "Translates domain names to IP addresses"],
        "answerIndex": 1,
        "explanation": "ASTR is an AI/ML tool used by DoT to detect and weed out mobile connections acquired using fraudulent documents."
    },
    {
        "id": "q_d6_6",
        "domain": 6,
        "page": "31",
        "difficulty": "core",
        "question": "Which suffix on a commercial SMS header indicates a Transactional message, and which indicates Government?",
        "options": ["-P and -S", "-T (Transactional) and -G (Government)", "-B and -G", "-S and -P"],
        "answerIndex": 1,
        "explanation": "Commercial SMS suffixes: -P Promotional, -S Service, -T Transactional, -G Government (registered on TRAI's blockchain DLT system)."
    },
    {
        "id": "q_d6_7",
        "domain": 6,
        "page": "31",
        "difficulty": "core",
        "question": "Normally, how many mobile connections can one person hold across all operators (and what is the limit in J&K, Assam, and North-East)?",
        "options": ["5 normally (3 in J&K, Assam, NE)", "9 normally (6 in J&K, Assam, NE)", "12 normally (9 in J&K, Assam, NE)", "6 normally (3 in J&K, Assam, NE)"],
        "answerIndex": 1,
        "explanation": "One person can normally hold up to 9 mobile connections across all operators; in J&K, Assam, and the North-East, the limit is 6."
    },
    {
        "id": "q_d6_8",
        "domain": 6,
        "page": "32",
        "difficulty": "tricky",
        "question": "After a SIM replacement, for how many days are you blocked from porting that mobile number?",
        "options": ["24 hours", "7 days", "30 days", "90 days"],
        "answerIndex": 1,
        "explanation": "After a SIM replacement, you cannot port the number for 7 days (giving the genuine owner time to detect fraud). Withdrawal window for unwanted port SMS is 24 hours; permanently disconnected numbers wait at least 90 days before reissue."
    },
    {
        "id": "q_d6_9",
        "domain": 6,
        "page": "32",
        "difficulty": "core",
        "question": "A permanently disconnected mobile number cannot be given to a new customer for at least how many days?",
        "options": ["30 days", "60 days", "90 days", "180 days"],
        "answerIndex": 2,
        "explanation": "A permanently disconnected mobile number is not reassigned to a new customer for at least 90 days."
    },
    {
        "id": "q_d6_10",
        "domain": 6,
        "page": "33",
        "difficulty": "tricky",
        "question": "Which section of the Information Technology Act, 2000 was struck down by the Supreme Court in 2015?",
        "options": ["Section 66C (identity theft)", "Section 66D (cheating by personation)", "Section 66A (offensive messages)", "Section 27"],
        "answerIndex": 2,
        "explanation": "Section 66A was struck down by the Supreme Court in 2015 as unconstitutional; 66C covers identity theft and 66D covers cheating by personation."
    },
    {
        "id": "q_d6_11",
        "domain": 6,
        "page": "33",
        "difficulty": "core",
        "question": "Under the DPDP Act, 2023, who is the 'Data Principal' and who is the 'Data Fiduciary'?",
        "options": ["You are the Data Fiduciary; the company is the Data Principal", "You (whose data is collected) are the Data Principal; the organisation deciding its use is the Data Fiduciary", "Both refer to CERT-In", "Parents are Data Fiduciaries"],
        "answerIndex": 1,
        "explanation": "Under DPDP Act 2023, the person whose data is collected is the Data Principal, and the organisation deciding how to use it is the Data Fiduciary."
    },
    {
        "id": "q_d6_12",
        "domain": 6,
        "page": "33",
        "difficulty": "core",
        "question": "Under CERT-In's 2022 directions, for how many days must service providers retain system logs?",
        "options": ["30 days", "90 days", "180 days", "365 days"],
        "answerIndex": 2,
        "explanation": "CERT-In's 2022 directions require service providers to keep system logs for 180 days."
    },

    # Domain 7: 5G & Next-Gen
    {
        "id": "q_d7_1",
        "domain": 7,
        "page": "35",
        "difficulty": "core",
        "question": "On what exact date were 5G services launched in India?",
        "options": ["15 August 2022", "1 October 2022", "26 January 2023", "27 July 2022"],
        "answerIndex": 1,
        "explanation": "5G services were launched in India on 1 October 2022."
    },
    {
        "id": "q_d7_2",
        "domain": 7,
        "page": "35",
        "difficulty": "core",
        "question": "Which 5G use-case family is designed for ultra-reliable, ~1 ms low-latency applications like remote surgery and driverless cars?",
        "options": ["eMBB", "URLLC", "mMTC", "VoNR"],
        "answerIndex": 1,
        "explanation": "URLLC (Ultra-Reliable Low-Latency Communication) provides ~1 ms latency for critical uses; eMBB is high speed, mMTC is massive IoT."
    },
    {
        "id": "q_d7_3",
        "domain": 7,
        "page": "35",
        "difficulty": "tricky",
        "question": "What are ITU IMT-2020's peak downlink speed and device-density targets for 5G?",
        "options": ["2 Mbps and 1,000 devices/km²", "20 Gbps peak downlink and up to 1 million devices/km²", "1 Tbps and 10 million devices/km²", "100 Mbps and 10,000 devices/km²"],
        "answerIndex": 1,
        "explanation": "ITU's IMT-2020 sets a 5G peak downlink rate of 20 Gbps, ~1 ms latency, and up to 1 million devices per square kilometre."
    },
    {
        "id": "q_d7_4",
        "domain": 7,
        "page": "36",
        "difficulty": "core",
        "question": "What is a 5G NR base station called, and what is the 4G core called?",
        "options": ["BTS; 5GC", "gNB; EPC (Evolved Packet Core)", "MSC; HLR", "ONT; GPON"],
        "answerIndex": 1,
        "explanation": "A 5G NR base station is called a gNB, 5G core is 5GC (Service-Based Architecture), and 4G core is Evolved Packet Core (EPC)."
    },
    {
        "id": "q_d7_5",
        "domain": 7,
        "page": "36",
        "difficulty": "core",
        "question": "Which operator was the first in India to launch Standalone (SA) 'True 5G' starting in October 2022?",
        "options": ["BSNL", "Bharti Airtel", "Reliance Jio", "Vodafone Idea"],
        "answerIndex": 2,
        "explanation": "Reliance Jio was the first operator in India to launch Standalone (SA) 5G in October 2022."
    },
    {
        "id": "q_d7_6",
        "domain": 7,
        "page": "37",
        "difficulty": "core",
        "question": "Creating multiple virtual networks on one shared physical 5G network (each with guaranteed performance) is called:",
        "options": ["Carrier aggregation", "Beamforming", "Network slicing", "Spectrum refarming"],
        "answerIndex": 2,
        "explanation": "Network slicing creates multiple virtual networks with guaranteed performance on one shared physical network."
    },
    {
        "id": "q_d7_7",
        "domain": 7,
        "page": "37",
        "difficulty": "core",
        "question": "Which institute led the eight-institute consortium that built India's indigenous 5G Testbed (dedicated May 2022)?",
        "options": ["IIT Bombay", "IIT Delhi", "IIT Madras", "IISc Bangalore"],
        "answerIndex": 2,
        "explanation": "The indigenous 5G Testbed was built with DoT funding by eight institutes led by IIT Madras."
    },
    {
        "id": "q_d7_8",
        "domain": 7,
        "page": "37",
        "difficulty": "tricky",
        "question": "What percentage of global 6G patents does the Bharat 6G Alliance aim for India to hold by 2030?",
        "options": ["5%", "10%", "25%", "50%"],
        "answerIndex": 1,
        "explanation": "The Bharat 6G Alliance aims for India to hold 10% of global 6G patents by 2030 (with commercial 6G expected around 2030, potentially up to 1 Tbps in THz bands)."
    },

    # Domain 8: Indigenous Technology & Manufacturing
    {
        "id": "q_d8_1",
        "domain": 8,
        "page": "39",
        "difficulty": "core",
        "question": "India is currently the world's ____ largest producer of mobile phones, and Make in India was launched in ____.",
        "options": ["Third; 2015", "Second; 2014", "First; 2018", "Fourth; 2021"],
        "answerIndex": 1,
        "explanation": "Make in India was launched in 2014, and India is the world's second-largest producer of mobile phones."
    },
    {
        "id": "q_d8_2",
        "domain": 8,
        "page": "40",
        "difficulty": "core",
        "question": "At India Mobile Congress 2025, what did the 'DSS' approach stand for?",
        "options": ["Digital Spectrum Security", "Design in India, Solve for India, Scale from India", "Direct Satellite Service", "Device Setu Standard"],
        "answerIndex": 1,
        "explanation": "'DSS' stands for Design in India, Solve for India, Scale from India."
    },
    {
        "id": "q_d8_3",
        "domain": 8,
        "page": "40",
        "difficulty": "core",
        "question": "Which was India's first public sector unit (PSU) after independence, focused on telecom manufacturing?",
        "options": ["BSNL", "C-DOT", "ITI Limited", "TCIL"],
        "answerIndex": 2,
        "explanation": "ITI Limited was India's first public sector unit after independence, focused on telecom manufacturing."
    },
    {
        "id": "q_d8_4",
        "domain": 8,
        "page": "40",
        "difficulty": "core",
        "question": "Which Indian standard is India's own 5G radio standard developed via TSDSI and accepted by ITU in 2021 for rural coverage?",
        "options": ["5G NR", "5Gi", "VoNR", "GPON"],
        "answerIndex": 1,
        "explanation": "5Gi was developed through TSDSI and accepted by ITU in 2021 to give wide-area 5G coverage in rural/remote areas with fewer towers."
    },
    {
        "id": "q_d8_5",
        "domain": 8,
        "page": "40",
        "difficulty": "tricky",
        "question": "In India's indigenous 4G/5G telecom stack consortium, which partner supplied the RAN and which supplied the 4G Core (EPC)?",
        "options": ["TCS supplied RAN; BSNL supplied EPC", "Tejas Networks supplied RAN; C-DOT supplied EPC (with TCS as integrator & BSNL rolling out)", "C-DOT supplied RAN; Tejas Networks supplied EPC", "ITI Limited supplied RAN; TRAI supplied EPC"],
        "answerIndex": 1,
        "explanation": "C-DOT supplied the 4G core (EPC), Tejas Networks supplied the RAN, TCS led as system integrator, and BSNL rolled it out."
    },
    {
        "id": "q_d8_6",
        "domain": 8,
        "page": "41",
        "difficulty": "core",
        "question": "From which place was BSNL's 'Swadeshi' 4G network launched on 27 September 2025?",
        "options": ["New Delhi", "Jharsuguda, Odisha", "Kolkata, West Bengal", "Chennai, Tamil Nadu"],
        "answerIndex": 1,
        "explanation": "On 27 September 2025, the PM launched BSNL's Swadeshi 4G network from Jharsuguda, Odisha (commissioning 97,500+ towers)."
    },
    {
        "id": "q_d8_7",
        "domain": 8,
        "page": "41",
        "difficulty": "core",
        "question": "Which portal lets manufacturers and importers register devices and obtain IMEI certificates free of charge?",
        "options": ["Tarang Sanchar", "Device Setu (ICDR)", "Chakshu", "Saral Sanchar"],
        "answerIndex": 1,
        "explanation": "Device Setu (ICDR) issues free IMEI certificates to keep fake and duplicate IMEIs out of the market."
    },

    # Domain 9: BharatNet & Rural Connectivity
    {
        "id": "q_d9_1",
        "domain": 9,
        "page": "43",
        "difficulty": "core",
        "question": "What was BharatNet originally named when it launched in 2011, and which company merged into BSNL in 2022 to speed it up?",
        "options": ["NOFN; BBNL merged into BSNL in 2022", "NBM; MTNL merged into BSNL", "USOF; C-DOT merged into BSNL", "GPON; TCIL merged into BSNL"],
        "answerIndex": 0,
        "explanation": "BharatNet began as the National Optical Fibre Network (NOFN) in 2011; BBNL merged into BSNL in 2022."
    },
    {
        "id": "q_d9_2",
        "domain": 9,
        "page": "44",
        "difficulty": "core",
        "question": "Why does the Amended BharatNet Programme (2023) replace older linear fibre networks with an IP-MPLS ring-based architecture?",
        "options": ["Rings are cheaper than straight lines", "If a cable is cut at one point in a ring, traffic automatically flows the other way with no downtime", "Rings do not need optical transceivers", "Rings carry electricity instead of light"],
        "answerIndex": 1,
        "explanation": "A ring topology forms a closed loop so traffic reroutes automatically in the opposite direction if cut at one point."
    },
    {
        "id": "q_d9_3",
        "domain": 9,
        "page": "44",
        "difficulty": "core",
        "question": "Which fund did the Telecommunications Act, 2023 replace with Digital Bharat Nidhi (DBN)?",
        "options": ["TTDF", "USOF (Universal Service Obligation Fund)", "PLI Fund", "ICNIRP Fund"],
        "answerIndex": 1,
        "explanation": "The Telecommunications Act, 2023 renamed/replaced USOF with Digital Bharat Nidhi (DBN)."
    },
    {
        "id": "q_d9_4",
        "domain": 9,
        "page": "45",
        "difficulty": "core",
        "question": "What are 'The Three A's of Universal Service'?",
        "options": ["Access, Action, Accuracy", "Availability, Accessibility, Affordability", "Authentication, Authorisation, Accounting", "Antenna, Allocation, Auction"],
        "answerIndex": 1,
        "explanation": "The Three A's of Universal Service are Availability, Accessibility, and Affordability."
    },
    {
        "id": "q_d9_5",
        "domain": 9,
        "page": "45",
        "difficulty": "tricky",
        "question": "Under DBN projects (4G Saturation), when is a village treated as 'covered'?",
        "options": ["When 100% of houses have fibre", "When more than 60% of ~20 key-spot 4G samples are stronger than about -110 dBm", "When at least 1 tower is built within 20 km", "When 50% of residents own 5G phones"],
        "answerIndex": 1,
        "explanation": "Engineers take ~20 signal samples at key spots (Anganwadi, Panchayat, school, market); >60% stronger than about -110 dBm counts as covered."
    },
    {
        "id": "q_d9_6",
        "domain": 9,
        "page": "45",
        "difficulty": "core",
        "question": "What do the domestic undersea cable projects CANI and KLI connect?",
        "options": ["Chennai-Andaman & Nicobar Islands (~2,300 km) and Kochi-Lakshadweep", "Kolkata-Andaman and Mumbai-Lakshadweep", "Chennai-Sri Lanka and Kochi-Maldives", "Mumbai-Goa and Kochi-Andaman"],
        "answerIndex": 0,
        "explanation": "CANI connects Chennai to the Andaman & Nicobar Islands (~2,300 km), and KLI connects Kochi to Lakshadweep."
    },

    # Domain 10: Research, Innovation & Emerging Tech
    {
        "id": "q_d10_1",
        "domain": 10,
        "page": "47",
        "difficulty": "core",
        "question": "In India, how many digits do M2M (Machine-to-Machine) SIM connection numbers have?",
        "options": ["10 digits", "11 digits", "13 digits", "15 digits"],
        "answerIndex": 2,
        "explanation": "While ordinary mobile connections get 10-digit numbers, M2M SIM connections in India get 13-digit numbers."
    },
    {
        "id": "q_d10_2",
        "domain": 10,
        "page": "48",
        "difficulty": "core",
        "question": "How does Edge Computing help 5G applications like factory robots or roadside accident cameras?",
        "options": ["By sending data to another country", "By processing data closer to where it is generated or used, reducing delay", "By replacing optical fibre with copper", "By turning off encryption"],
        "answerIndex": 1,
        "explanation": "Edge computing processes data near the source instead of a distant data centre, reducing round-trip latency."
    },
    {
        "id": "q_d10_3",
        "domain": 10,
        "page": "48",
        "difficulty": "core",
        "question": "Which wireless communication technology uses visible light to carry data, and which uses quantum physics to detect eavesdropping on keys?",
        "options": ["NFC and Bluetooth", "Li-Fi and QKD (Quantum Key Distribution)", "Wi-Fi and GPON", "ISAC and NTN"],
        "answerIndex": 1,
        "explanation": "Li-Fi (Light Fidelity) uses visible light to carry data; QKD uses quantum physics to detect eavesdropping on encryption keys."
    },
    {
        "id": "q_d10_4",
        "domain": 10,
        "page": "48",
        "difficulty": "tricky",
        "question": "What percentage of Digital Bharat Nidhi (formerly USOF) collections is earmarked for the Telecom Technology Development Fund (TTDF)?",
        "options": ["2%", "5%", "10%", "30%"],
        "answerIndex": 1,
        "explanation": "5% of Digital Bharat Nidhi (formerly USOF) collections are earmarked for TTDF grants to start-ups, MSMEs, academia, and R&D institutions."
    },
    {
        "id": "q_d10_5",
        "domain": 10,
        "page": "48",
        "difficulty": "core",
        "question": "How many 5G Use Case Labs in higher educational institutions were announced in the Union Budget 2023-24?",
        "options": ["25", "50", "100", "500"],
        "answerIndex": 2,
        "explanation": "100 5G Use Case Labs were announced in Union Budget 2023-24 to train students and researchers in 5G applications."
    },

    # Domain 11: Reforms & Spectrum Management
    {
        "id": "q_d11_1",
        "domain": 11,
        "page": "50",
        "difficulty": "core",
        "question": "Which DoT wing prepares the National Frequency Allocation Plan (NFAP), and which committee clears tower height/location near airports?",
        "options": ["SACFA prepares NFAP; WPC clears towers", "WPC Wing prepares NFAP; SACFA clears tower height and location", "TRAI prepares NFAP; TEC clears towers", "CCA prepares NFAP; MIB clears towers"],
        "answerIndex": 1,
        "explanation": "WPC Wing prepares NFAP; SACFA (Standing Advisory Committee on Radio Frequency Allocation) clears tower height and location, especially near airports."
    },
    {
        "id": "q_d11_2",
        "domain": 11,
        "page": "51",
        "difficulty": "core",
        "question": "Which spectrum band is ideal for wide rural coverage, and which band (n78) was the key 5G mid-band in India's 2022 auction?",
        "options": ["26 GHz for rural; 700 MHz for mid-band", "700 MHz (low band) for rural coverage; 3.3-3.6 GHz (band n78) as key 5G mid-band", "1800 MHz for rural; 850 MHz for mmWave", "2.4 GHz for rural; 26 GHz for mid-band"],
        "answerIndex": 1,
        "explanation": "Low band (700 MHz) travels farthest for rural coverage; 3.3-3.6 GHz (n78) balances coverage and capacity; 26 GHz is mmWave."
    },
    {
        "id": "q_d11_3",
        "domain": 11,
        "page": "51",
        "difficulty": "core",
        "question": "What are private 5G networks set up by enterprises for their own use called?",
        "options": ["VNO", "CNPN (Captive Non-Public Networks)", "GMPCS", "IP-I"],
        "answerIndex": 1,
        "explanation": "Enterprise private 5G networks are called Captive Non-Public Networks (CNPN)."
    },
    {
        "id": "q_d11_4",
        "domain": 11,
        "page": "51",
        "difficulty": "tricky",
        "question": "Which two colonial-era Acts were repealed by Section 60 of the Telecommunications Act, 2023?",
        "options": ["TRAI Act 1997 and IT Act 2000", "Indian Telegraph Act, 1885 and Indian Wireless Telegraphy Act, 1933", "Consumer Protection Act 2019 and Telegraph Wires Act 1950", "Posts Act 1898 and Telecom Act 1999"],
        "answerIndex": 1,
        "explanation": "Section 60 repealed the Indian Telegraph Act, 1885 and the Indian Wireless Telegraphy Act, 1933. (The Telegraph Wires (Unlawful Possession) Act, 1950 was repealed separately via the Repealing and Amending Act, 2023.)"
    },
    {
        "id": "q_d11_5",
        "domain": 11,
        "page": "52",
        "difficulty": "core",
        "question": "Under the Telecommunications Act, 2023, what is the maximum penalty for providing false information to get a SIM?",
        "options": ["6 months and/or ₹10,000", "1 year and/or ₹1 lakh", "Up to 3 years imprisonment and/or fine up to ₹50 lakh", "Only a warning"],
        "answerIndex": 2,
        "explanation": "Providing false information to obtain a SIM can lead to imprisonment of up to 3 years and/or a fine of up to ₹50 lakh."
    },
    {
        "id": "q_d11_6",
        "domain": 11,
        "page": "52",
        "difficulty": "core",
        "question": "Under the Telecom Cyber Security Rules, 2024, within how many hours must a telecom entity report a security incident to the Government?",
        "options": ["Within 1 hour", "Within 6 hours", "Within 24 hours", "Within 7 days"],
        "answerIndex": 1,
        "explanation": "A telecom entity must report a security incident to the Government within 6 hours of becoming aware of it."
    },
    {
        "id": "q_d11_7",
        "domain": 11,
        "page": "53",
        "difficulty": "core",
        "question": "Under NSDTS (2020), who is the designated authority that decides 'trusted sources' for telecom network equipment?",
        "options": ["TRAI Chairman", "National Cyber Security Coordinator (NCSC)", "ISRO Chairman", "RBI Governor"],
        "answerIndex": 1,
        "explanation": "The National Cyber Security Coordinator (NCSC) decides trusted sources, supported by the Trusted Telecom Portal (TTP)."
    },
    {
        "id": "q_d11_8",
        "domain": 11,
        "page": "53",
        "difficulty": "core",
        "question": "What does 'net neutrality' mean?",
        "options": ["Free internet for students", "ISPs must treat all data equally without blocking, slowing down or charging extra for particular content", "Sharing one tower between two operators", "Eliminating international roaming charges"],
        "answerIndex": 1,
        "explanation": "Net neutrality means ISPs should treat all data equally without blocking, throttling, or charging extra for specific content."
    },

    # Domain 12: Satellite Communications
    {
        "id": "q_d12_1",
        "domain": 12,
        "page": "55",
        "difficulty": "core",
        "question": "In which years were Sputnik 1 (world's first artificial satellite) and Aryabhata (India's first satellite) launched?",
        "options": ["1957 and 1975", "1969 and 1984", "1947 and 1965", "1955 and 1971"],
        "answerIndex": 0,
        "explanation": "Sputnik 1 was launched in 1957; India's first satellite Aryabhata followed in 1975."
    },
    {
        "id": "q_d12_2",
        "domain": 12,
        "page": "55",
        "difficulty": "core",
        "question": "On a communication satellite, what does a transponder do, and why do uplink and downlink use different frequencies?",
        "options": ["Generates solar power; saves battery", "Receives, amplifies, shifts frequency and sends signal back; prevents interference", "Stores photos; increases latency", "Connects only to fibre cables"],
        "answerIndex": 1,
        "explanation": "The transponder amplifies and shifts the frequency of the uplink signal before transmitting the downlink so they don't interfere."
    },
    {
        "id": "q_d12_3",
        "domain": 12,
        "page": "55-56",
        "difficulty": "core",
        "question": "At approximately what altitude does a Geostationary Orbit (GEO) satellite sit, and why does a DTH dish stay pointed at one spot?",
        "options": ["500-2,000 km; it orbits every 90 minutes", "~36,000 km (35,786 km); its 24-hour orbit matches Earth's rotation so it appears fixed", "1,500 km; it hovers on drones", "100,000 km; it uses lasers"],
        "answerIndex": 1,
        "explanation": "GEO satellites orbit at ~36,000 km (35,786 km) with a 24-hour period, appearing fixed in the sky."
    },
    {
        "id": "q_d12_4",
        "domain": 12,
        "page": "56",
        "difficulty": "core",
        "question": "Why do Low Earth Orbit (LEO) broadband systems (~500-2,000 km) require constellations of thousands of satellites?",
        "options": ["Each satellite is too heavy", "Each LEO satellite covers only a small area and moves quickly across the sky", "They cannot use transponders", "To block radio interference from Wi-Fi"],
        "answerIndex": 1,
        "explanation": "LEO satellites are close to Earth (giving low latency) but cover a small area and move fast, requiring constellations of thousands."
    },
    {
        "id": "q_d12_5",
        "domain": 12,
        "page": "56-57",
        "difficulty": "tricky",
        "question": "How far beyond India's borders does ISRO's regional navigation system NavIC provide coverage?",
        "options": ["About 500 km", "About 1,500 km", "About 10,000 km", "Only inside state capitals"],
        "answerIndex": 1,
        "explanation": "NavIC covers India and a region extending about 1,500 km beyond its borders (and GPS/GNSS works without SIM or mobile data)."
    },
    {
        "id": "q_d12_6",
        "domain": 12,
        "page": "57",
        "difficulty": "core",
        "question": "Under the Telecommunications Act, 2023, how is spectrum assigned for satellite services like GMPCS, and which agency authorises private space activities?",
        "options": ["By auction; TRAI", "Administratively (without auction); IN-SPACe", "By lottery; BSNL", "Free for all; MIB"],
        "answerIndex": 1,
        "explanation": "First Schedule satellite services like GMPCS get spectrum administratively (not by auction); IN-SPACe (under Dept of Space) is the single-window agency for private space activity."
    },

    # Appendices A & B rapid-check questions
    {
        "id": "q_app_1",
        "domain": 13,
        "page": "58",
        "difficulty": "core",
        "question": "Which helpline/code matches: (1) Online financial fraud, (2) Spam/DND, (3) Porting UPC, (4) Spoofed +91 international call?",
        "options": ["112, 1900, 1909, 14422", "1930, 1909, 1900, 1963", "1098, 1930, 14422, 140", "1963, 1909, 1930, 112"],
        "answerIndex": 1,
        "explanation": "1930 = cyber financial fraud; 1909 = DND/spam; 1900 = PORT/CANCEL UPC; 1963 (or 1800-110-420) = spoofed +91 international calls."
    },
    {
        "id": "q_app_2",
        "domain": 13,
        "page": "59-61",
        "difficulty": "core",
        "question": "What do the abbreviations TAFCOP and TCCCPR stand for?",
        "options": [
            "Telecom Authority for Consumer Protection / Telecom Call Centre Control Plan",
            "Telecom Analytics for Fraud management and Consumer Protection / Telecom Commercial Communications Customer Preference Regulations",
            "Telecom Agency for Cyber Operations / Telecom Carrier Compliance Protocol",
            "Technical Audit for Cellular Operators / Telecom Consumer Care Policy"
        ],
        "answerIndex": 1,
        "explanation": "TAFCOP = Telecom Analytics for Fraud management and Consumer Protection; TCCCPR = Telecom Commercial Communications Customer Preference Regulations."
    },
    {
        "id": "q_app_3",
        "domain": 13,
        "page": "59-61",
        "difficulty": "tricky",
        "question": "What do OPGW, PLMN, and CSSR stand for in Appendix B?",
        "options": [
            "Optical Power Grid Wave / Public Line Mobile Number / Cellular Signal Strength Rate",
            "Optical Ground Wire / Public Land Mobile Network / Call Setup Success Rate",
            "Open Packet Gateway / Private Local Mobile Network / Call Switching Service Rate",
            "Optical Glass Wire / Portable Landline Mobile Network / Carrier Signal Success Ratio"
        ],
        "answerIndex": 1,
        "explanation": "OPGW = Optical Ground Wire; PLMN = Public Land Mobile Network; CSSR = Call Setup Success Rate."
    }
]

# Build comprehensive Spaced Repetition Flashcards
flashcards = []

def add_card(cid, domain, card_type, front, back, hint=""):
    flashcards.append({
        "id": cid,
        "domain": domain,
        "type": card_type,
        "front": front,
        "back": back,
        "hint": hint
    })

# 1. All Quick Revision & Key Terms from Domains 1-12
for dom in kb["domains"]:
    d_id = dom["id"]
    for idx, kt in enumerate(dom["key_terms"]):
        add_card(
            f"fc_d{d_id}_kt_{idx}",
            d_id,
            "Key Term",
            f"[Domain {dom['code']}] What is '{kt['term']}'?",
            kt["meaning"],
            f"Page {dom['pages']}"
        )
    for idx, qr in enumerate(dom["quick_revision"]):
        add_card(
            f"fc_d{d_id}_qr_{idx}",
            d_id,
            "Quick Revision",
            f"[Domain {dom['code']}] Recall this key revision point #{idx+1} from '{dom['title']}':",
            qr,
            f"Page {dom['pages']}"
        )

# 2. High-yield exact numbers & rules flashcards
numbers_cards = [
    (1, "Date of India's first commercial mobile call (and who called whom)?", "31 July 1995 — Jyoti Basu (CM, West Bengal, Kolkata) called Sukh Ram (Union Minister of Communications, New Delhi)."),
    (1, "Date VSNL launched commercial public internet in India (and when Tata acquired it)?", "15 August 1995 (acquired by Tata Group in 2002)."),
    (1, "What prefix became mandatory in January 2021 for landline-to-mobile calls?", "Prefix 0."),
    (1, "Theoretical peak speed of GPRS (2.5G) & ITU IMT-2000 3G speed targets?", "GPRS ~171 kbps; 3G IMT-2000: ~2 Mbps stationary, 384 kbps moving."),
    (2, "How many Licensed Service Areas (LSAs) does India have, and what were they earlier called?", "22 LSAs; earlier called TERM cells, and before that VTM cells."),
    (2, "India's 5G base station EMF exposure limit progression (2012 -> Feb 2025 -> Sep 2026)?", "2012: 1/10th of ICNIRP (1 W/m²); Feb 2025: 5 W/m²; Sep 2026: 10 W/m² (aligned with ICNIRP)."),
    (2, "How often must operators submit EMF self-certification for a BTS?", "At installation, after any upgrade, and once every 3 years."),
    (2, "RF spectrum frequency range & FM radio broadcast band?", "RF range: ~3 kHz to 300 GHz; FM radio: ~88-108 MHz."),
    (3, "Percentage of India's international internet & voice traffic carried by submarine cables?", "Over 95% (5 landing cities: Mumbai [main hub], Chennai, Kochi, Tuticorin, Thiruvananthapuram)."),
    (3, "Convert 100 Mbps into megabytes per second (MB/s).", "12.5 MB/s (divide Mbps by 8 because 1 byte = 8 bits)."),
    (3, "Four NBM 2.0 targets for 2030?", "2.70 lakh villages on OFC (95% uptime), 90% anchor institutions with broadband, >=100 Mbps avg fixed download, 30% sustainable-energy towers."),
    (4, "When did India's internet connections and broadband connections cross 100 crore?", "Total internet: June 2025; Broadband alone: November 2025 (TRAI data)."),
    (4, "PM-WANI approval date, PDO licence/fee rule, and Central Registry operator?", "Approved December 2020; PDOs need NO licence and NO fee; Central Registry maintained by C-DOT."),
    (5, "IMEI length, check code, SAR limit in India, and SAR check code?", "IMEI: 15 digits (*#06#); SAR limit: 1.6 W/kg averaged over 1 g of tissue (*#07#)."),
    (5, "Panic button activation on Indian phones?", "Press the power button 3 times quickly -> calls 112."),
    (6, "Chakshu reporting window for suspected fraud?", "Within the last 30 days (even if no money was lost)."),
    (6, "Maximum mobile connections per person in India (and exception states)?", "9 across all operators; 6 in Jammu & Kashmir, Assam, and the North-East."),
    (6, "SIM replacement porting lock, port withdrawal window, and disconnected number cooling period?", "7 days no-porting after SIM replacement; 24-hour CANCEL window; at least 90 days before reissuing a disconnected number."),
    (6, "CERT-In 2022 system log retention period?", "180 days."),
    (7, "5G India launch date & IMT-2020 Speed/Delay/Scale targets?", "1 October 2022; peak 20 Gbps, ~1 ms latency, up to 1 million devices/km²."),
    (7, "6G timeline, Bharat 6G Vision year, patent target & potential speed?", "Commercial 6G ~2030; Bharat 6G Vision (2023); Bharat 6G Alliance targets 10% global 6G patents; up to 1 Tbps in THz bands."),
    (8, "Date & location of BSNL's Swadeshi 4G launch?", "27 September 2025 from Jharsuguda, Odisha (97,500+ towers commissioned)."),
    (9, "4G Saturation approval date, target villages & village coverage criterion?", "27 July 2022; ~24,680 villages; >60% of ~20 key-spot samples stronger than about -110 dBm."),
    (9, "Length of the CANI submarine cable?", "About 2,300 km (Chennai to Andaman & Nicobar Islands, USOF funded)."),
    (10, "M2M SIM number length vs ordinary mobile number length in India?", "M2M SIM = 13 digits; ordinary mobile = 10 digits."),
    (10, "TTDF funding share & Budget 2023-24 5G Use Case Labs count?", "5% of DBN collections earmarked for TTDF; 100 5G Use Case Labs."),
    (11, "Telecommunications Act, 2023 passage dates & repealed Acts?", "Passed 20-21 December 2023; Sec 60 repealed 1885 & 1933 Acts (1950 Act repealed separately)."),
    (11, "Penalty for false info to obtain a SIM & Telecom Cyber Security Rules incident reporting deadline?", "Up to 3 years imprisonment and/or up to ₹50 lakh fine; report cyber incidents within 6 hours."),
    (12, "GEO vs LEO altitude & NavIC coverage beyond India's borders?", "GEO ~36,000 km (35,786 km, 24h orbit); LEO ~500-2,000 km; NavIC covers India + ~1,500 km.")
]

for idx, (d_id, q, a) in enumerate(numbers_cards):
    add_card(f"fc_num_{idx}", d_id, "Fact & Number", q, a)

# 3. Timeline flashcards
for idx, t in enumerate(kb["timeline"]):
    add_card(f"fc_tl_{idx}", t["domain"], "Timeline", f"When did this happen? {t['event']}", t["year"])

# 4. Helplines & Portals flashcards
for idx, h in enumerate(kb["helplines_and_codes"]):
    add_card(f"fc_hl_{idx}", 13, "Helpline / Code", f"When do you use '{h['code']}' ({h['category']})?", f"{h['purpose']} — Scenario: {h['scenario']}")

for idx, p in enumerate(kb["portals"]):
    add_card(f"fc_pt_{idx}", 13, "Official Portal", f"What is '{p['portal']}' ({p['owner']}) used for?", p["purpose"])

# 5. All Abbreviations from Appendix B
for idx, ab in enumerate(kb["abbreviations"]):
    add_card(f"fc_ab_{idx}", 13, "Abbreviation", f"Expand the abbreviation: {ab['abbr']}", ab["full"], "Appendix B")

(DATA_DIR / "questions.json").write_text(json.dumps(questions, ensure_ascii=False, indent=2), encoding="utf-8")
(DATA_DIR / "flashcards.json").write_text(json.dumps(flashcards, ensure_ascii=False, indent=2), encoding="utf-8")

# Also emit standalone JS bundle so web/index.html works both via HTTP server and file://
bundle = {
    "knowledge_base": kb,
    "questions": questions,
    "flashcards": flashcards
}
(WEB_DIR / "bundle_data.js").write_text(
    "window.__TELECOM_QUIZ_DATA__ = " + json.dumps(bundle, ensure_ascii=False) + ";\n",
    encoding="utf-8"
)

print(f"Generated {len(questions)} MCQs, {len(flashcards)} flashcards, and web/bundle_data.js")
