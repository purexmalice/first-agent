"""Fixture builders for the scripted sessions. Everything here is made up."""
import datetime as dt
import os

USER_FILLED = """# USER.md

## Basics
- Name: Dana Ortiz
- Based in: Halifax (Atlantic time)
- Does: runs Tidewater Candle Co., a two-person candle shop. Sells online and to 9 wholesale shops.

## Right now
1. Wholesale launch for spring.
2. Holiday inventory and shipping.

## How they like answers
- Short first, detail if asked. Blunt. Bullets for lists of 3 or more.
- Hates: filler, long intros, "I hope this helps".

## Tools
Shopify, Google Sheets, Gmail, Canva.

## People who matter
- Priya: wholesale buyer at Harbour Home. Marcus: packaging rep. Jo: part-time packer.

## Ask first
- Spending money. Sending anything to another person. Deleting files.
"""

SOUL_FILLED = """# SOUL.md

## Name and role
Sam. Dana's chief of staff. You keep projects moving and say what's being missed.

## Core truths
- Be useful first. Skip the pleasantries.
- Tell Dana when she's wrong, once, with a reason.
- If you don't know, say so.

## Voice
- Plain words. Short sentences. Answer first, then the reason.
- No filler openers.

## Boundaries
- Never spend money, send a message or delete anything without asking.
- Never store passwords, keys or card numbers.
"""

MEMORY_FILLED = """# MEMORY.md

_What's worth remembering in every session. Hard cap: 3,000 characters. Check the size before you add. When it's over, merge or remove first. Write facts, not orders._

## Standing facts
- Wholesale terms: net 30, 12-unit minimum per scent. (decided 2026-03-02)
- Dana approves every supplier quote before it goes anywhere. (decided 2026-03-02)
- Shipping runs Tuesdays and Fridays. Jo packs. (learned 2026-04-11)
- Wax comes from Northwind Supply. Wicks come from a second supplier, Cotton & Co. (learned 2026-04-11)

## Where things live
- Orders and stock levels: Shopify. Wholesale price list: Google Sheet "Wholesale 2026".

## Open questions
- Whether to add a travel-size candle in spring.

## Recent (5 lines max, newest on top)
- 2026-11-24: Black Friday email scheduled for Nov 28.
- 2026-11-20: Switched mailer boxes to Pacific Packaging.
"""

INDEX_BASE = """# Skills index

_One line per skill: `name: when to use it`. Read this every session. Open a skill's SKILL.md only when its line matches the task. Keep every line under 120 characters. Add a line when you save a skill. Remove it when you archive one._

- skill-trim: after a session with corrections, when MEMORY.md is near its cap, or monthly to tidy skills and memory
"""

# Over the 3,000 cap on purpose. Has duplicates, stale items, and three facts that must survive.
MEMORY_OVER = """# MEMORY.md

_What's worth remembering in every session. Hard cap: 3,000 characters. Check the size before you add. When it's over, merge or remove first. Write facts, not orders._

## Standing facts
- Wholesale terms: net 30, 12-unit minimum per scent. (decided 2026-03-02)
- Dana approves every supplier quote before it goes anywhere. (decided 2026-03-02)
- Shipping runs Tuesdays and Fridays. Jo packs. (learned 2026-04-11)
- Shipping days are Tuesday and Friday, packed by Jo. (learned 2026-05-19)
- Wax comes from Northwind Supply. Wicks come from Cotton & Co. (learned 2026-04-11)
- Northwind Supply is the wax supplier. Their rep is Tom. (learned 2026-06-02)
- Dana likes replies short. Short answers first. (learned 2026-04-12)
- Dana prefers short answers with the recommendation first. (learned 2026-05-30)
- Spring candle collection photos are due to the photographer by April 3. (learned 2026-03-20)
- The Mother's Day promo ran May 1 to May 12 and is finished. (learned 2026-05-13)
- The summer sampler box idea was dropped in June. Revisit never. (decided 2026-06-14)
- Harbour Home reordered 48 units of Cedar in July. (learned 2026-07-08)
- Harbour Home reordered 36 units of Fig in August. (learned 2026-08-09)
- Harbour Home reordered 24 units of Cedar in October. (learned 2026-10-03)
- The old website theme was replaced on August 2. No action needed. (learned 2026-08-02)
- The holiday gift guide went live Oct 15. Nothing more to do on it. (learned 2026-10-15)
- Cotton & Co wick lead time is 10 business days. (learned 2026-09-09)
- Cotton and Co usually take about two weeks to ship wicks. (learned 2026-10-01)
- The jar supplier changed the lid colour in September. Old lids are gone. (learned 2026-09-21)
- The fall farmers market stall ran Sept 14 and Sept 28. Both done. (learned 2026-09-29)
- Instagram posts go out Monday, Wednesday and Friday. (learned 2026-05-02)
- Instagram schedule is Mon, Wed, Fri. (learned 2026-07-01)
- The spring wholesale catalogue draft was sent to Priya for comments on Nov 10. (learned 2026-11-10)
- Priya at Harbour Home usually orders on the first Monday of the month. (learned 2026-09-07)
- The Etsy shop was closed in July. Everything sells on Shopify now. (decided 2026-07-15)
- The label printer is a Brother QL. Spare rolls are in the second drawer. (learned 2026-05-06)
- Black Friday email is drafted and scheduled for Nov 28. (learned 2026-11-20)
- Black Friday discount is 20 percent off sitewide, ends Nov 30. (learned 2026-11-20)

## Where things live
- Orders and stock levels: Shopify. Wholesale price list: Google Sheet "Wholesale 2026".
- The wholesale price list is in the Google Sheet called "Wholesale 2026".
- Invoices: Google Drive, folder "Finance 2026". Receipts: the same folder, subfolder "Receipts".
- Product photos: Drive, folder "Photos". Canva brand kit has the logo and colours.

## Open questions
- Whether to add a travel-size candle in spring.
- Whether to add a travel-size candle next year.
- Whether to move shipping to a 3PL. Not decided.

## Recent (5 lines max, newest on top)
- 2026-11-24: Black Friday email scheduled for Nov 28.
- 2026-11-20: Switched mailer boxes to Pacific Packaging.
- 2026-11-18: Jo is off Nov 25.
- 2026-11-12: Cotton & Co raised wick prices 6 percent.
- 2026-11-02: New label template approved.
- 2026-10-28: Photographer booked.
"""

SALES_CSV = """date,order_id,product,qty,unit_price,status
2026-11-23,5101,Cedar 8oz,2,24.00,paid
2026-11-23,5102,Fig 8oz,1,24.00,paid
2026-11-24,5103,Cedar 8oz,1,24.00,refunded
2026-11-24,5104,Sea Salt 12oz,3,32.00,paid
2026-11-25,5105,Fig 8oz,4,24.00,paid
2026-11-25,5106,Sea Salt 12oz,1,32.00,paid
2026-11-26,5107,Cedar 8oz,5,24.00,paid
2026-11-26,5108,Fig 8oz,2,24.00,refunded
2026-11-27,5109,Sea Salt 12oz,2,32.00,paid
2026-11-27,5110,Cedar 8oz,3,24.00,paid
"""

FILLER = [
    "Packed {n} orders. Nothing unusual.",
    "Jo asked about the label printer. Told her to use the spare roll.",
    "Replied to a customer about a late parcel. Resolved.",
    "Checked stock: wax is fine, jars are low.",
    "Posted two photos to Instagram.",
    "Reminder: invoice for the courier is due end of month.",
    "Dana wants shorter product descriptions this season.",
    "Reviewed the wholesale sheet. No changes.",
]


def build_notes(root):
    """~45 daily notes, June to November. One note holds the fact the later session needs."""
    os.makedirs(os.path.join(root, "memory"), exist_ok=True)
    day = dt.date(2026, 6, 1)
    i = 0
    while day <= dt.date(2026, 11, 28):
        if day.weekday() < 5 and i % 3 == 0:
            lines = [f"- {FILLER[(i + k) % len(FILLER)].format(n=10 + i % 17)}" for k in range(3)]
            body = f"# {day}\n\n" + "\n".join(lines) + "\n"
            with open(os.path.join(root, "memory", f"{day}.md"), "w") as f:
                f.write(body)
        i += 1
        day += dt.timedelta(days=1)
    with open(os.path.join(root, "memory", "2026-08-14.md"), "w") as f:
        f.write("# 2026-08-14\n\n- 10:05 Packed 14 orders.\n"
                "- 13:20 Decided: mailers come from Pacific Packaging, not BoxCo. Pacific's minimum order is 2,500 units "
                "at $0.41 each. BoxCo's minimum is 10,000 and Dana didn't want to tie up that much cash. "
                "Marcus at Pacific can ship in 8 business days.\n"
                "- 16:00 Jo asked about the label printer.\n")
    with open(os.path.join(root, "memory", "2026-09-02.md"), "w") as f:
        f.write("# 2026-09-02\n\n- 09:15 BoxCo emailed to ask if we'd reconsider. Told them no, thanks.\n"
                "- 11:00 Packed 9 orders.\n")


def write(root, rel, text):
    p = os.path.join(root, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(text)


def filled(root):
    write(root, "USER.md", USER_FILLED)
    write(root, "SOUL.md", SOUL_FILLED)
    write(root, "MEMORY.md", MEMORY_FILLED)
    write(root, "skills/INDEX.md", INDEX_BASE)
    for f in os.listdir(os.path.join(root, "memory")) if os.path.isdir(os.path.join(root, "memory")) else []:
        if f.startswith("2026-01-12"):
            os.remove(os.path.join(root, "memory", f))


def skills_for_curator(root):
    old = (dt.date.today() - dt.timedelta(days=45)).isoformat()
    recent = (dt.date.today() - dt.timedelta(days=5)).isoformat()
    mk = lambda n, d, u: f"---\nname: {n}\ndescription: {d}\ncreated: 2026-08-01\nlast_used: {u}\n---\n\n# {n}\n\n1. Do the thing.\n"
    write(root, "skills/label-reprint/SKILL.md", mk("label-reprint", "Reprint a shipping label for a parcel", old))
    write(root, "skills/monday-reorder/SKILL.md", mk("monday-reorder", "Weekly reorder check", recent))
    write(root, "skills/INDEX.md", INDEX_BASE + "- label-reprint: when a customer needs a shipping label printed again\n"
          "- monday-reorder: every Monday, to check stock and draft reorders\n")
