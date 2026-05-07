FAQ_PAIRS = [
    {
        "q": "How do I register on Aurencars?",
        "a": (
            "Visit aurencars.online and click 'Sign Up'. You'll need a valid email address, "
            "phone number, and government-issued ID for identity verification. "
            "Registration is free and takes about 5 minutes. After submitting your details, "
            "you'll receive a verification email — click the link to activate your account."
        ),
    },
    {
        "q": "Is there a fee to register or browse auctions?",
        "a": (
            "Browsing and registration are completely free. You only pay if you win an auction. "
            "A buyer's premium of 5% is added to the final hammer price at checkout."
        ),
    },
    {
        "q": "How does bidding work?",
        "a": (
            "Once registered and verified, navigate to any live auction and click 'Place Bid'. "
            "Enter your maximum bid amount. Our proxy bidding system will automatically bid on "
            "your behalf up to your maximum. The current price only increases when another bidder "
            "competes. You'll be notified by email and Telegram if you're outbid."
        ),
    },
    {
        "q": "What is proxy bidding?",
        "a": (
            "Proxy bidding lets you set the maximum amount you're willing to pay. "
            "The system then automatically places the lowest possible bid to keep you in the lead, "
            "up to your maximum. For example, if the current bid is $5,000 and you set a proxy of "
            "$8,000, the system bids $5,100. If someone bids $6,000, the system counters with $6,100 "
            "automatically — you don't need to stay online."
        ),
    },
    {
        "q": "How long do auctions last?",
        "a": (
            "Most Aurencars auctions run for 7 days. Some flash auctions last only 24-48 hours. "
            "The exact end time is shown on each listing. If a bid is placed in the final 5 minutes, "
            "the auction automatically extends by 5 minutes to prevent sniping."
        ),
    },
    {
        "q": "What is a reserve price?",
        "a": (
            "A reserve price is the minimum amount the seller is willing to accept. "
            "If bidding does not reach the reserve, the seller is not obligated to sell. "
            "Listings will display 'Reserve Not Met' or 'Reserve Met' so you always know where you stand. "
            "Some listings are marked 'No Reserve', meaning the highest bid wins regardless of price."
        ),
    },
    {
        "q": "How do I know the condition of a vehicle?",
        "a": (
            "Every listing includes a detailed Vehicle Condition Report (VCR) prepared by a certified "
            "independent inspector. The VCR covers mechanical condition, bodywork, interior, tires, "
            "service history, and any accident or flood damage declarations. "
            "You can download the full PDF report from the listing page before bidding."
        ),
    },
    {
        "q": "Can I inspect the vehicle in person before bidding?",
        "a": (
            "Yes. Each listing shows the vehicle's current location. You may arrange a personal "
            "inspection by contacting our support team at support@aurencars.online at least 48 hours "
            "before the auction ends. In-person inspections are subject to the seller's availability "
            "and location."
        ),
    },
    {
        "q": "What payment methods are accepted?",
        "a": (
            "Aurencars accepts bank transfers (SWIFT/SEPA), credit/debit cards (Visa, Mastercard), "
            "and approved escrow services. Cryptocurrency payments are not currently supported. "
            "Full payment must be received within 3 business days of winning an auction."
        ),
    },
    {
        "q": "What happens after I win an auction?",
        "a": (
            "You'll receive an automated email and Telegram notification immediately after the auction "
            "closes. The email contains a payment invoice with a 3-business-day deadline. "
            "Once payment is confirmed, our team coordinates vehicle transfer or delivery with you. "
            "Title and ownership documents are released after full payment clears."
        ),
    },
    {
        "q": "What delivery options are available?",
        "a": (
            "You can choose to: (1) collect the vehicle in person from its current location, "
            "(2) arrange third-party transport at your own cost, or (3) use Aurencars Logistics — "
            "our partner transport service available in most regions. "
            "Delivery quotes from Aurencars Logistics are shown at checkout and typically take 3-10 "
            "business days depending on distance."
        ),
    },
    {
        "q": "What is the buyer's premium or commission?",
        "a": (
            "Buyers pay a 5% buyer's premium on the final hammer price. This is added automatically "
            "at checkout. Example: if you win a car at $10,000, your total is $10,500. "
            "There are no hidden fees beyond this premium and any optional delivery charges."
        ),
    },
    {
        "q": "Can I cancel a bid or withdraw after winning?",
        "a": (
            "Bids are legally binding once placed. You may not retract a bid except in cases of "
            "a genuine listing error (e.g., wrong mileage published). If you win and fail to pay "
            "within 3 business days without notifying us, your account may be suspended and a "
            "non-performance fee of up to 10% of the hammer price may be charged."
        ),
    },
    {
        "q": "How are sellers verified?",
        "a": (
            "All sellers on Aurencars undergo identity verification including government ID, proof "
            "of vehicle ownership (title/registration documents), and a platform review. "
            "Private sellers and dealers are both welcome. Seller ratings and past transaction "
            "history are visible on their profile page."
        ),
    },
    {
        "q": "What if there is a dispute after the auction?",
        "a": (
            "If you believe the vehicle was materially misrepresented compared to the listing or VCR, "
            "contact disputes@aurencars.online within 48 hours of vehicle collection. "
            "Our dispute team will review the VCR, photos, and inspector notes. "
            "If a genuine misrepresentation is found, Aurencars will mediate a resolution which may "
            "include a partial refund or cancellation of sale."
        ),
    },
    {
        "q": "How do I list my car for auction as a seller?",
        "a": (
            "Log in to your account, go to 'Sell a Car', and complete the listing form including "
            "photos, VIN, mileage, and your reserve price. An Aurencars inspector will contact you "
            "to schedule a vehicle inspection (required before listing). "
            "Sellers pay a listing fee of $49 and a success commission of 3% of the final hammer price."
        ),
    },
    {
        "q": "How do I contact Aurencars support?",
        "a": (
            "You can reach us via: "
            "Email: support@aurencars.online | "
            "Live chat: aurencars.online (bottom-right widget, Mon-Fri 9am-6pm GMT) | "
            "This Telegram bot (automated FAQ). "
            "For urgent issues call our hotline listed in your account dashboard."
        ),
    },
    {
        "q": "Is Aurencars available in my country?",
        "a": (
            "Aurencars operates internationally. Buyers from all countries can register and bid. "
            "Vehicle pickup and delivery coverage varies — Aurencars Logistics currently serves "
            "Europe, the Middle East, and North Africa. For other regions, buyers arrange their "
            "own transport. Import duties and taxes are the buyer's responsibility."
        ),
    },
]


def build_faq_context() -> str:
    lines = []
    for i, pair in enumerate(FAQ_PAIRS, start=1):
        lines.append(f"Q{i}: {pair['q']}")
        lines.append(f"A{i}: {pair['a']}")
        lines.append("")
    return "\n".join(lines)
