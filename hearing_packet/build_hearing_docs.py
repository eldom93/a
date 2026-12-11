#!/usr/bin/env python3
"""Build motion, proposed order, and Exhibit A PDFs for 25-12729-393."""

from pathlib import Path

from fpdf import FPDF

from exhibit_a_items import SECTIONS


CAUSE = "NO. 25-12729-393"
HERE = Path(__file__).resolve().parent


class Doc(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Times", "I", 9)
        self.cell(0, 8, "Cause No. 25-12729-393  |  Eldomiaty v. Soh  |  393rd District Court", align="C")
        self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font("Times", "I", 9)
        self.cell(0, 8, f"Page {self.page_no()} of {{nb}}", align="C")


def caption(pdf):
    pdf.set_font("Times", "B", 12)
    pdf.cell(0, 6, CAUSE, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_font("Times", "B", 11)
    for line in [
        "IN THE MATTER OF THE MARRIAGE OF",
        "NYERA ELDOMIATY AND ANDREW KHENG BEE SOH",
        "IN THE 393RD JUDICIAL DISTRICT COURT",
        "DENTON COUNTY, TEXAS",
    ]:
        pdf.cell(0, 5.5, line, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)


def body(pdf, text):
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Times", "", 11)
    pdf.multi_cell(0, 5.5, text)
    pdf.ln(1)


def heading(pdf, text):
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Times", "B", 11)
    pdf.cell(0, 6, text, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)


def bullet(pdf, text):
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Times", "", 11)
    pdf.cell(8, 5.5, "-")
    pdf.multi_cell(0, 5.5, text)
    pdf.set_x(pdf.l_margin)


def build_motion(path):
    """Working draft / hearing copy of Petitioner's Motion for New Trial.

    The live file-stamped motion (Envelope 122486990) remains the filed
    original. This draft matches the Proposed Order and is for the hearing
    binder or re-filing only if the Court directs.
    """
    pdf = Doc(format="Letter")
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    caption(pdf)
    pdf.set_font("Times", "B", 12)
    pdf.multi_cell(
        0,
        6,
        "PETITIONER'S MOTION FOR NEW TRIAL\n"
        "AND TO MODIFY, CORRECT, OR REFORM THE DECREE",
        align="C",
    )
    pdf.ln(3)
    body(
        pdf,
        "Petitioner, Nyera Eldomiaty, appearing pro se, moves the Court under "
        "Texas Rules of Civil Procedure 320 and 329b, and under the Court's "
        "authority to modify, correct, or reform its judgment, for a new trial "
        "limited to the property division, or alternatively for an order "
        "reforming the Final Decree of Divorce signed October 16, 2026, as "
        "stated below.",
    )
    heading(pdf, "I. Background")
    body(
        pdf,
        "1. This is a divorce case. The Court signed a Final Decree of Divorce "
        "on October 16, 2026. The divorce itself and the safety and protective "
        "provisions in that Decree should remain in effect.",
    )
    body(
        pdf,
        "2. Petitioner's clothing, furniture, household goods, personal effects, "
        "cat and pet property, records and identity documents, electronics, and "
        "other personal belongings remain at Respondent's residence or in "
        "Respondent's possession, including property at 4400 Coney Island Drive, "
        "Frisco, Texas 75036.",
    )
    body(
        pdf,
        "3. The October 16, 2026 Decree did not expressly award Petitioner those "
        "belongings as her sole and separate property in a form that allows "
        "lawful retrieval without personal contact with Respondent. Leaving that "
        "property unawarded or unclear is not just and right.",
    )
    heading(pdf, "II. Grounds")
    body(
        pdf,
        "4. A new trial limited to the property division, or reformation of the "
        "Decree as to that property, is required because:",
    )
    for item in [
        "the Decree failed to expressly divide and award Petitioner her separate "
        "and personal property remaining at Respondent's residence;",
        "Petitioner will be irreparably harmed if that property is sold, damaged, "
        "discarded, or withheld;",
        "reforming the property division does not require reopening the divorce "
        "or disturbing safety orders already in the Decree;",
        "retrieval must occur only through a constable, sheriff, civil standby, "
        "licensed attorney, court-approved neutral, or other method approved in "
        "writing by this Court, so Petitioner is not required to meet Respondent "
        "or disclose Petitioner's location.",
    ]:
        bullet(pdf, item)
    pdf.ln(1)
    heading(pdf, "III. Relief requested")
    body(
        pdf,
        "5. Petitioner asks the Court to GRANT this Motion in part and to enter "
        "an order substantially in the form of the Proposed Order filed with or "
        "after this Motion, including that:",
    )
    for item in [
        "the divorce granted October 16, 2026 remains in effect and is not set aside;",
        "Petitioner is awarded as her sole and separate property, and Respondent "
        "is divested of, the property described in Exhibit A (including any "
        "supplement filed before the hearing), and the categories stated in the "
        "Proposed Order;",
        "retrieval occurs only through law enforcement, a constable or sheriff, "
        "civil standby, licensed attorney, court-approved neutral, or another "
        "method approved in writing by this Court, with no requirement that "
        "Petitioner meet Respondent or go to Respondent's residence;",
        "Respondent shall not hide, damage, transfer, sell, or interfere with "
        "property awarded to Petitioner, and shall make it available for "
        "retrieval within fourteen (14) days of the Order or on the date set by "
        "the civil-standby officer;",
        "Petitioner's residential address, telephone number, workplace, and safe "
        "location remain confidential;",
        "no protective order, bond condition, or no-contact order is reduced or "
        "replaced by the property order.",
    ]:
        bullet(pdf, item)
    pdf.ln(1)
    body(
        pdf,
        "6. Petitioner does not ask this Court to reopen the divorce, to place "
        "medical or shelter records in the public file, or to require any "
        "in-person exchange with Respondent.",
    )
    heading(pdf, "IV. Prayer")
    body(
        pdf,
        "WHEREFORE, Petitioner prays that the Court grant this Motion in part; "
        "reform the property division as stated in the Proposed Order and "
        "Exhibit A; keep the divorce and all safety provisions in effect; and "
        "grant such other relief to which Petitioner may be entitled.",
    )
    sign_block(pdf)
    pdf.ln(8)
    pdf.set_font("Times", "B", 11)
    pdf.cell(0, 6, "CERTIFICATE OF SERVICE", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    body(
        pdf,
        "I certify that a true copy of this Motion will be served on Respondent "
        "through eFile and Serve (or as otherwise ordered) at the service "
        "contacts on file for this cause.",
    )
    pdf.set_font("Times", "", 11)
    pdf.cell(0, 6, "_________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Nyera Eldomiaty, Petitioner, Pro Se", new_x="LMARGIN", new_y="NEXT")
    pdf.output(path)


def build_order(path):
    pdf = Doc(format="Letter")
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    caption(pdf)
    pdf.set_font("Times", "B", 12)
    pdf.multi_cell(
        0,
        6,
        "ORDER ON PETITIONER'S MOTION FOR NEW TRIAL\nAND TO MODIFY, CORRECT, OR REFORM THE DECREE",
        align="C",
    )
    pdf.ln(4)
    body(
        pdf,
        "On the date signed below, the Court considered Petitioner's Motion for New Trial "
        "and to Modify, Correct, or Reform the Decree, filed November 16, 2026. Petitioner, "
        "Nyera Eldomiaty, appeared pro se. Respondent, Andrew Kheng Bee Soh, was served "
        "with the motion.",
    )
    body(
        pdf,
        "The Court finds that the Final Decree of Divorce signed October 16, 2026, did not "
        "expressly award Petitioner her clothing, furniture, household goods, and personal "
        "belongings remaining at Respondent's residence. The Court finds that reforming the "
        "decree as to that property is just and right, and that the divorce itself and the "
        "safety provisions already in the decree should remain in effect.",
    )
    heading(pdf, "IT IS ORDERED:")
    body(
        pdf,
        "1. Petitioner's Motion is GRANTED in part. The Court reforms the property division "
        "in the Final Decree of Divorce signed October 16, 2026, as stated in this Order. "
        "The divorce granted in that Decree remains in effect. This Order does not reopen "
        "or set aside the divorce.",
    )
    body(
        pdf,
        "2. Petitioner is awarded as her sole and separate property, and Respondent is "
        "divested of all right, title, interest, and claim to the property described in "
        "Exhibit A, including any supplement filed before the hearing, and specifically to:"
    )
    for item in [
        "all clothing, jewelry, personal effects, furniture, household goods, and belongings of Petitioner that are at Respondent's residence or in Respondent's possession, including the items listed in Exhibit A;",
        "Petitioner's cat and all pet-related property;",
        "Petitioner's legal, identification, immigration, medical, financial, tax, insurance, employment, family, and sentimental records and documents;",
        "Petitioner's phones, computers, tablets, chargers, drives, and digital accounts and contents belonging to Petitioner;",
        "all other personal property belonging to Petitioner, whether now in Petitioner's possession or later recovered.",
    ]:
        bullet(pdf, item)
    pdf.ln(1)
    body(
        pdf,
        "3. The cat, pet-related property, Petitioner's records, and Petitioner's identity "
        "documents remain awarded to Petitioner as stated in the October 16, 2026 Decree.",
    )
    body(
        pdf,
        "4. Any retrieval or exchange of property awarded to Petitioner shall occur only "
        "through law enforcement, a constable or sheriff, civil standby, a licensed attorney, "
        "a court-approved neutral, or another method approved in writing by this Court. "
        "Petitioner is not required to meet Respondent, go to Respondent's residence, or "
        "disclose Petitioner's location. Respondent shall not be present at Petitioner's "
        "location. No-contact and protective-order rules control any retrieval.",
    )
    body(
        pdf,
        "5. Respondent shall not hide, damage, transfer, sell, or interfere with property "
        "awarded to Petitioner. Respondent shall make that property available for retrieval "
        "under paragraph 4 within fourteen (14) days of this Order, or on the date set by "
        "the constable, sheriff, or civil-standby officer.",
    )
    body(
        pdf,
        "6. Petitioner's residential address, telephone number, workplace, and safe location "
        "shall not be stated in this Order and shall remain confidential. Petitioner may be "
        "contacted only through email at eldomiatyn@yahoo.com or through the District Clerk.",
    )
    body(
        pdf,
        "7. Nothing in this Order modifies, reduces, limits, or replaces any protective order, "
        "temporary ex parte protective order, emergency protection order, bond condition, "
        "criminal no-contact order, or other safety order. If any part of this Order conflicts "
        "with a more protective order, the more protective order controls.",
    )
    body(
        pdf,
        "8. All other relief requested in the Motion and not granted in this Order is denied.",
    )
    pdf.ln(8)
    pdf.set_font("Times", "", 11)
    pdf.cell(0, 6, "SIGNED on _________________________, 2026.", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(16)
    pdf.cell(0, 6, "_________________________________", align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Times", "B", 11)
    pdf.cell(0, 6, "JUDGE PRESIDING", align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.set_font("Times", "", 10)
    pdf.multi_cell(
        0,
        5,
        "APPROVED AS TO FORM:\n\n"
        "_________________________________\n"
        "Nyera Eldomiaty, Petitioner, Pro Se\n"
        "eldomiatyn@yahoo.com\n"
        "Address and phone confidential, on file with the District Clerk",
    )
    pdf.output(path)


def sign_block(pdf):
    pdf.ln(6)
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Times", "", 11)
    pdf.cell(0, 6, "Respectfully submitted,", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.cell(0, 6, "_________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Nyera Eldomiaty, Petitioner, Pro Se", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "eldomiatyn@yahoo.com", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Address and phone confidential, on file with the District Clerk", new_x="LMARGIN", new_y="NEXT")


def emit_items(pdf, start_n, items):
    n = start_n
    pdf.set_font("Times", "", 10)
    for text_item in items:
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(0, 5, f"{n}. {text_item}")
        n += 1
    return n


def build_exhibit(path):
    pdf = Doc(format="Letter")
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    caption(pdf)
    pdf.set_font("Times", "B", 12)
    pdf.multi_cell(0, 6, "EXHIBIT A\nPETITIONER'S PROPERTY LIST", align="C")
    pdf.ln(3)
    body(
        pdf,
        "This list identifies property Petitioner asks the Court to award to her and to allow "
        "to be retrieved from Respondent's residence, 4400 Coney Island Drive, Frisco, Texas "
        "75036, only through a constable, sheriff, or civil standby, with movers present so "
        "the retrieval is one trip. Property is stored in the guest bedroom, garage, and "
        "closet, including wrapped furniture and sealed boxes, and also in other rooms shown "
        "in photographs. Petitioner asks for every item belonging to her in those locations, "
        "not only the items already photographed.",
    )
    heading(pdf, "How retrieval should work")
    body(
        pdf,
        "One civil-standby or constable date. Movers load from the guest bedroom, garage, "
        "closet, and any other room where Petitioner's property is kept. Wrapped furniture "
        "and boxes marked as Petitioner's are taken intact. Petitioner is not present at "
        "Respondent's residence. Respondent is not present at the load-out.",
    )
    heading(pdf, "Locations at 4400 Coney Island Drive, Frisco, Texas 75036")
    body(
        pdf,
        "Guest bedroom: furniture, boxes, and personal belongings of Petitioner, including "
        "items still wrapped or packed.",
    )
    body(
        pdf,
        "Garage: wrapped furniture, boxed household goods, and other property of Petitioner "
        "stored there.",
    )
    body(
        pdf,
        "Closet: clothing, packed belongings, and other property of Petitioner.",
    )
    body(
        pdf,
        "Other rooms: dresser, mirror, clothing, bags, bathroom products, hair tools, kitchen, "
        "pantry, living room, and personal effects shown in Petitioner's photographs, and "
        "any other property of Petitioner in the residence. Petitioner claims the white GE "
        "washer, the white GE dryer, and both bidets. Some photographs are older and show "
        "16837 Aventura, where Petitioner lived before marriage and before the move to Frisco. "
        "Petitioner is not renting 16837 Aventura. Every object in those photographs is still "
        "claimed if it is at 4400 Coney Island Drive, Frisco, Texas 75036. Retrieval is from "
        "the Frisco address only. Apartment-installed stove, refrigerator, shower fixtures, tub, toilet bowls, "
        "over-range microwave, and apartment door hardware are not claimed.",
    )
    body(
        pdf,
        "This list names each object visible in the photographs. It does not group bottles, "
        "tubes, jars, cases, or tools under a single label. Where a brand is readable, the "
        "brand is stated. Where a label is not readable, the object is still listed by "
        "color, shape, or container. Counts on clothing-bag labels are Petitioner's counts.",
    )
    n = 1
    for section_title, items in SECTIONS:
        heading(pdf, section_title)
        n = emit_items(pdf, n, items)
        pdf.ln(1)
    heading(pdf, "Category awards requested")
    cats = [
        "A. All of Petitioner's clothing, shoes, jewelry, and personal effects at Respondent's residence, whether or not separately photographed, including the pair of dark-brown leather tall riding boots, the Marciano Guess black faux-leather shirt dress, the beige and white grommet garment, the black puffer vest with pearl snaps, the peach Champion hoodie, each Steve Madden pump, the Tory Burch Miller sandals, each shoe on the rolling shoe rack and on the closet floor, the CONAIR InfinitiPRO steamer bag, the two gray plastic rolling drawers and every rolled garment and pair of jeans in them, and every labeled bag and box in the closet photographs.",
        "B. All furniture and household goods belonging to Petitioner at Respondent's residence, including the dresser, both beds and white bedding, matching cutout nightstands and twisted lamps, teal tufted bench at the foot of the upholstered-headboard bed, desks, office chair, dining table and each dining chair, sunburst wall mirror, bar stools, tufted benches, area rugs, sofas and throw pillows, marble-look coffee table, glass coffee table, two brown leather poufs with white starburst stitching, full-length wood-framed floor mirror, oval gray-framed standing mirror, black-framed wall mirror, carved-wood cabinet, nested console tables, black metal X-frame glass console, folding tray table, white folding table, whiteboard and rolling easel, metal etagere and the candles, both red vases, plant, books, white ceramic vase, and gold pyramid on it, mirrored side tables, laundry sorter, rolling shoe rack, two gray plastic rolling drawers, media console, humidifier, macrame wall hangings, floating shelves, green shelves, six silver shelf brackets, three rectangular green marble slabs, seafoam glass vase, brown ribbed vase, snake plant, television mount, robot vacuum, white GE washer, white GE dryer, both bidets, and any other furniture, furnishings, or household items that are Petitioner's.",
        "C. Every personal-care bottle, tube, jar, compact, brush, hair tool, hair product, facial device, and medication belonging to Petitioner, including the Dyson Supersonic Vinca Blue and Rose dryer in its box, the FOREO UFO 2, the teal FOREO Luna, FOREO facial devices, LUSH tins and tubes, Vanicream, gua sha, rose quartz roller, the shower water filter, the hanging shower caddy that hangs on the shower head, shower caddy bottles, the wooden bath brush, makeup photographed on a hotel vanity, the Omron blood-pressure monitor, the navy manual blood-pressure cuff and stethoscope, the white hair-removal device, the Gently Soap box, Dove, U by Kotex Balance, Tampax, Gillette Venus ComfortGlide, Burt's Bees lip balms, Loctite Super Glue, silicone bra inserts, the Anastasia Beverly Hills palette, the Bobbi Brown Night Drama palette, the false-eyelash tray, and each object listed above. This category is not a single grouped label.",
        "D. Kitchenware belonging to Petitioner: Le Creuset blue enameled Dutch oven, KitchenAid stand mixer, espresso/coffee machine, toaster oven, knife block and the knives in it, SodaStream, air fryer, hand mixer, silverware, cooking utensils, blender, All-Clad pans, bakeware, food storage, dishes, glassware, kettles, packed-pantry food named product-by-product (Bobo's Chocolate Chip Oat Bites, Progresso Bread Crumbs, Sahale, Wonderful pistachios, Farmhouse Hearty White, HEB Ginger Ale, Perrier, Harvest Snaps, Dixie cups, Hunt's, Thai Kitchen, Barnana, KIND, bubly, La Croix, Ozarka, Dasani, Bounty 30 Triples, and the rest), 2022 pantry non-perishable food named product-by-product (Clorox Disinfecting Wipes 142, Green Life paper towels, Gold tortillas, extra Hunt's, Jolly, extra Dasani, and the rest), wrap-drawer goods (Reynolds Wrap Heavy Duty, Reynolds plastic wrap, Glad Cling Wrap, Hefty bags, COVID-19 at-home tests), under-sink goods (Glad ForceFlex 120, Cascade Complete, Windex, Dawn, Dawn Platinum Powerwash), banana hanger, Vita Coco Cooking, baking flour, 2022 laundry products, baskets and bins, Indian Coffee House / Match / Equator / Peace coffee, and small appliances. Built-in or apartment-installed stove, refrigerator, shower fixtures, tub, toilet bowls, garbage disposal, faucet, dishwasher, and apartment door hardware are not claimed.",
        "E. Petitioner's cat and all pet-related property, including the Litter-Robot gray automatic litter box, orange covered litter box, orange hard-sided pet carrier, Arm and Hammer Slide litter box, chrome cat tree or shelf frame, sisal scratching posts, KONG figure-8 toy, black automatic pet feeder, pet water fountain with green daisy lid, bowls, UV cat-urine light, Arm and Hammer pet stain and odor eliminator, veterinary records, microchip registration, medications, food, litter, carriers, and supplies.",
        "F. Petitioner's records and identity documents, including legal, identification, immigration, medical, financial, tax, insurance, employment, family, and sentimental records; books packed in the Living Room box; every notebook, journal, notepad, and handwritten note; and the videos, course files, and study recordings of what Petitioner learned over the years.",
        "G. Phones, computers, tablets, all four MacBook Pros (including the 13-inch M2 8GB/256GB unit and its Apple box, adapter, and cable), Verizon Jetpack MiFi, DYMO LetraTag, Samsung monitors, Epson EcoTank printer, SIIG USB-C Dual 4K Docking Station with PD (JU-DK0B11-S1), keyboard, chargers, drives, DeWalt tools, Ryobi yellow-and-black cordless drill and case, Energizer lantern, screwdriver set, 3M Filtrete 12x12x1 filters, aluminum step ladder, and digital accounts and contents belonging to Petitioner, including every file, note, photo, and video on those devices.",
        "H. All other personal property belonging to Petitioner at Respondent's residence or in Respondent's possession.",
    ]
    for line in cats:
        pdf.set_x(pdf.l_margin)
        pdf.set_font("Times", "", 11)
        pdf.multi_cell(0, 5.5, line)
        pdf.ln(0.5)
    pdf.ln(2)
    heading(pdf, "Retrieval")
    body(
        pdf,
        "Petitioner is not required to meet Respondent or go to Respondent's residence. "
        "Retrieval shall occur only through law enforcement, a constable or sheriff, civil "
        "standby, or another method approved in writing by the Court. Packed boxes and "
        "garment bags are to be taken intact so the load-out is one trip.",
    )
    heading(pdf, "Photographs")
    body(
        pdf,
        "Exhibit A-1 and following are the earlier photographs of the dresser, mirror, hair "
        "dryer, phone, blood-pressure cuff, clothing, bags, and bathroom products. Exhibit A-10 "
        "and following are Petitioner's photographs IMG_0442 through IMG_0534 (92 images), "
        "the further photographs sent November 22, 2026 of the bedroom, closet, kitchen, "
        "cat property, tools, and living room, untitled folder 7 (110 photographs), "
        "New Folder With Items (121 photographs), Archive.zip (98 unique photographs "
        "of the packed home, dated September 16, 2026), and the further November 22, 2026 "
        "photographs of the four MacBook Pros, packed pantry, 2022 laundry baskets, Dyson "
        "Supersonic, Omron monitor, DYMO LetraTag, Sportheer weights, riding boots, coffee, "
        "kitchen wrap drawer, junk drawer, under-sink, cabinets, island, and sink, and the "
        "further Archive.zip photographs of the tool shelf, the interior of the white GE dryer, "
        "the cat area, the vanity, the packed BANDAGE DRESSES / BUTTON DOWN SHIRTS / "
        "OUTERWEAR / TURTLENECKS bags, the glass food-storage cabinet, and the griddle, and "
        "Archive 2.zip photographs of the media console, silver vases, floor-mirror wicker basket, "
        "Le Creuset Dutch oven, glass cloche, and yellow pasta box, and Archive 3.zip and "
        "Archive 4.zip photographs of the Litter-Robot, Epson EcoTank desk, laundry shelf above "
        "the white GE washer, utensil drawer, blender cabinet, freezer, jeans baskets, "
        "CASUAL SYNTHETIC LONG SLEEVE DRESSES / SYNTHETIC JUMPERS / SKIRTS bags, "
        "crystal shower-curtain rings, and the X-frame console, and Archive 5.zip photographs "
        "of the Omron monitor, cuff, blue sticky note, and foil packet on the carpet by the easel, "
        "and Archive 7.zip (Archive 6 folder) photographs of the same pantry, laundry shelf, "
        "desk, freezer, utensil drawer, blender cabinet, jeans baskets, labeled bags, "
        "shower curtain, and living room already listed above, and untitled folder.zip "
        "photographs of the dresser makeup drawer (Anastasia, Bobbi Brown Night Drama, "
        "lash tray), the refrigerator interior, SHORTS bag 4, the Withings scale, and "
        "the 2022 Whirlpool laundry basket (the 2022 Whirlpool washer is not claimed), "
        "and New Folder With Items / New Folder With Items 2 photographs of the packed-pantry "
        "close-ups (Bobo's Chocolate Chip Oat Bites, Progresso Bread Crumbs, Sahale, Wonderful "
        "pistachios, Farmhouse Hearty White, HEB Ginger Ale, Perrier, Harvest Snaps, Dixie cups), "
        "the FOREO UFO devices, the labeled bags RAZER BACK TANKS, CASHMERE SWEATERS 5, "
        "LONG SLEEVE T SHIRTS 3, and COVERUPS 17, the lint bin, the DisplayLink dock, "
        "and the black-and-white wall art above the tufted bench, and New Folder With Items 3 "
        "photographs of the Litter-Robot, and the further New Folder With Items / New Folder "
        "With Items 2 set (November 22) photographs of the SIIG USB-C Dual 4K dock, the labeled "
        "bags BODY SUITS / NON SYNTHETIC dresses / WORK OUT TOPS / SYNTHETIC MAXI AND MIDI "
        "DRESSES 20, the Wigs $1000 box, the 3M Filtrete filters, the step ladder, the ironing "
        "board, the orange pet carrier, the Arm & Hammer Slide litter box, the refrigerator-door "
        "bottles, and the freezer-door baguette and ice cream bars, and untitled folder.zip "
        "(eb51) photographs of the Aussie dry shampoo, the Charmin pack in the bathroom cabinet, "
        "the Pedigree bag, the Collagen + MCT tub, and the nightstand tissue box, and New Folder "
        "With Items 3 through 6 (November 22) photographs that overlap those same objects, "
        "and the further November 22 photographs of the bathroom hallway, living room looking "
        "into the kitchen, closet (garment steamer and each shoe on the rolling rack), "
        "upholstered-headboard bed, marble-dresser bedroom, and office desk, and the further "
        "November 22 living-room photographs of the etagere candles, red vase, pinecone print, "
        "floating shelves, humidifier, hallway tufted bench, X-frame console close-up, and "
        "second-bathroom towel and toilet paper, and the further November 22 photographs of "
        "the kitchen orange-flower vases, knife block, checkered oven towel, Blu-ray player "
        "on the media console, matching left cutout nightstand and lamp, teal tufted bench "
        "and the pillows on it, and the glass coffee table (Bubba bottle, Sharpies, plate, fork), "
        "and the photograph of three rectangular green marble slabs on the living-room rug, "
        "and the further photographs of four orange-flower vases, the snake plant and fruit "
        "bowl on the island, two black faceted vases and palm stems, two brown leather poufs "
        "with white starburst stitching, two red vases and the white ceramic vase on the "
        "etagere, each dining chair, the sunburst wall mirror, the seafoam glass vase with "
        "yellow peonies, and the brown ribbed vase, and the further photographs of "
        "the three green marble slabs mounted as shelves with six silver "
        "brackets, the shower water filter, the hanging shower caddy that hangs on the shower head, the wooden bath brush, the white folding table, the "
        "Home Depot extra-length box, Vanicream, LUSH, the teal FOREO Luna, gua sha, rose "
        "quartz roller, and Petitioner's makeup photographed on a hotel vanity, and the further "
        "photographs of the sticky-note wall, leaning whiteboard with the Blank Screen list, "
        "two white fluffy rugs, printer cord, orange bucket and floor makeup by the wood-framed "
        "mirror, and the packed pantry already named product-by-product, and the further photographs "
        "of each Steve Madden pump, the Tory Burch Miller sandals, the Marciano Guess black "
        "faux-leather shirt dress, the beige and white grommet garment, the CONAIR InfinitiPRO "
        "steamer bag, each hanging garment on the closet rods, the two gray plastic drawers of "
        "rolled tops and rolled jeans, Dawn Platinum Powerwash under the sink, the Gently Soap "
        "box, U by Kotex Balance, Tampax, Gillette Venus ComfortGlide, Burt's Bees, the navy "
        "blood-pressure cuff and stethoscope, and the white hair-removal device. Hotel furniture, "
        "hotel telephone, hotel lamp, hotel bed, and hotel wall art are not claimed. "
        "Some of those photographs are older and show 16837 Aventura, where Petitioner lived "
        "before marriage and before the move to Frisco, including a bedroom with the television "
        "on the folding tray, the teal laundry baskets, the floor-level makeup organizer, the "
        "dresser, and the dining set. Petitioner is not renting 16837 Aventura. Every object "
        "in those photographs is still claimed if it is at 4400 Coney Island Drive, Frisco, "
        "Texas 75036. Retrieval is from the Frisco address only. "
        "The apartment door lock, tub, shower fixtures, built-in vanity, sink, faucet, towel rings, "
        "blinds, over-range microwave, kitchen island cabinets, stove, ceiling lights, refrigerator appliance, Xbox game console, closet rod, built-in closet shelves, garbage disposal (Badger 5), chandelier, ceiling fan, wall niches, and wood-look floor in those photographs are not claimed. "
        "Additional photographs may be added before the hearing.",
    )
    pdf.ln(8)
    pdf.set_font("Times", "", 11)
    pdf.cell(0, 6, "Respectfully submitted,", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.cell(0, 6, "_________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Nyera Eldomiaty, Petitioner, Pro Se", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "eldomiatyn@yahoo.com", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Address and phone confidential, on file with the District Clerk", new_x="LMARGIN", new_y="NEXT")
    pdf.output(path)



def build_notice(path):
    """Notice of Hearing — fill date/time after Latchaw confirms a setting."""
    pdf = Doc(format="Letter")
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    caption(pdf)
    pdf.set_font("Times", "B", 12)
    pdf.multi_cell(0, 6, "NOTICE OF HEARING", align="C")
    pdf.ln(4)
    body(
        pdf,
        "TO ALL PARTIES AND THEIR COUNSEL OF RECORD:",
    )
    body(
        pdf,
        "Please take notice that Petitioner's Motion for New Trial and to Modify, Correct, "
        "or Reform the Decree, filed November 16, 2026 (envelope 122486990), is set for hearing "
        "as follows:",
    )
    pdf.ln(2)
    pdf.set_font("Times", "", 11)
    for line in [
        "Date:     _______________________________",
        "Time:     _______________________________",
        "Place:    393rd Judicial District Court, Denton County, Texas",
        "          (or Zoom / remote, if the Court so directs)",
        "Length:   30 minutes",
    ]:
        pdf.set_x(pdf.l_margin)
        pdf.cell(0, 6, line, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    body(
        pdf,
        "The Court will consider reforming the Final Decree of Divorce signed October 16, 2026, "
        "as to Petitioner's personal property remaining at Respondent's residence, as described "
        "in Petitioner's Motion and Exhibit A, without reopening or setting aside the divorce "
        "itself. Petitioner will present a Proposed Order.",
    )
    body(
        pdf,
        "Petitioner's residential address and telephone number are confidential and on file "
        "with the District Clerk. Petitioner may be contacted only through email at "
        "eldomiatyn@yahoo.com or through the District Clerk. Do not place Petitioner's address "
        "or phone number on this Notice or on any related setting communication.",
    )
    pdf.ln(6)
    pdf.set_font("Times", "", 11)
    pdf.cell(0, 6, "Respectfully submitted,", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.cell(0, 6, "_________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Nyera Eldomiaty, Petitioner, Pro Se", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "eldomiatyn@yahoo.com", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Address and phone confidential, on file with the District Clerk", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.set_font("Times", "B", 11)
    pdf.cell(0, 6, "CERTIFICATE OF SERVICE", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    body(
        pdf,
        "I certify that on _________________, 202___, a true and correct copy of this Notice "
        "of Hearing was served through the e-file and serve system on all parties entitled to "
        "service, including service to andysoh480@gmail.com.",
    )
    pdf.ln(8)
    pdf.set_font("Times", "", 11)
    pdf.cell(0, 6, "_________________________________", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Nyera Eldomiaty, Petitioner, Pro Se", new_x="LMARGIN", new_y="NEXT")
    pdf.output(path)


if __name__ == "__main__":
    build_motion(HERE / "Motion_for_New_Trial_DRAFT.pdf")
    build_order(HERE / "Proposed_Order_on_Motion_for_New_Trial.pdf")
    build_exhibit(HERE / "Exhibit_A_Property_List.pdf")
    build_notice(HERE / "Notice_of_Hearing_Motion_for_New_Trial.pdf")
    print("ok")
