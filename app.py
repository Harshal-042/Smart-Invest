from flask import Flask, render_template, request, redirect, session, url_for
import pymysql
from flask_bcrypt import Bcrypt
from config import Config
from datetime import datetime
import random


app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = 'smartinvest_secret_key'

bcrypt = Bcrypt(app)

articles = {

"stock": {
"title": "Stock Market Basic",
"summary": "Stocks are simply an investment method to build wealth. When you invest in the stock of a company, it means you own a share in the company that issued the stock.",
"image": "sip.jpg",
"category": "Investment",
"content": """
A stock market is similar to a share market. A share market is where the shares are issued or traded in. The primary difference between the two is that the stock market lets an individual trade in bonds, 
mutual funds, derivatives, shares of a company, etc. On the other hand, a share market only allows the trading of shares.Companies raise money on the stock market by selling ownership stakes to investors. These equity stakes are known as shares of stock. 
By listing shares for sale on the stock exchanges that make up the stock market, companies get access to the capital they need to operate and expand their businesses without having to take on debt. Investors benefit by exchanging their money for shares on the stock market.
As companies put that money to grow and expand their businesses, it profits the investors as their shares of stock become more valuable over time, leading to capital gains. In addition, companies pay dividends to their shareholders as their profits grow.
The performances of individual stocks vary widely over time but taken as a whole, the stock market has historically rewarded investors with average annual returns of around 10%, making it one of the most reliable ways of growing your money.
"""
},

"roadmap": {
"title": "Beginners Investment Roadmap",
"summary": "Understand how mutual funds work and why they are ideal for beginners.",
"image": "mutualfund.jpg",
"category": "Learning",
"content": """
A beginner investment roadmap starts with defining financial goals, building an emergency fund, and understanding risk tolerance. 
Beginners should prioritize diversified, low-cost options like index funds or ETFs, using automated, regular investing (SIPs) to build long-term wealth while minimizing, but not eliminating, market risk.A few people may stumble into financial security. But for most people, the only way to attain financial security is to save and invest over a long period of time. You just need to have your money work for you. That’s investing.
Knowing how to secure your financial well-being is one of the most important things you’ll ever need in life. You don’t have to be a genius to do it. You just need to know a few basics, form a plan, and be ready to stick to it. There is no guarantee that you’ll make money from investments you make. But if you get the facts about saving and investing and follow through with an intelligent plan, you should be able to gain financial security over the years and enjoy the benefits of managing your money. 
"""
},

"inflation": {
"title": "Inflation and Your Money",
"summary": "Explore ELSS, PPF and NPS options to reduce tax liability.",
"image": "tax.jpg",
"category": "Finance",
"content": """
Inflation reduces your purchasing power by increasing the cost of goods and services, meaning your money buys less over time. It erodes the real value of cash and savings, making it essential to invest in assets that grow faster than inflation—such as equities or real estate—to maintain your standard of living.Inflation occurs when prices rise across the economy, decreasing the purchasing power of your money. 
In 1980, for example, a movie ticket cost on average $2.89. By 2025, the average price of a movie ticket rose to $16.08.
Don’t think of inflation in terms of higher prices for just one item or service, however. Inflation refers to the broad increase in prices across a sector or an industry, like the automotive or energy business—and ultimately a country’s entire economy.
The chief measures of U.S. inflation are the Consumer Price Index (CPI), the Producer Price Index (PPI) and the Personal Consumption Expenditures Price Index (PCE), all of which use varying measures to track the change in prices consumers pay and producers receive in industries across the whole American economy.
"""
},

"skill": {
"title": "The Essential Skills for Today’s Finance Professionals",
"summary": "Cryptocurrency markets continue to grow with increasing adoption.",
"image": "bitcoin.jpg",
"category": "Investment",
"content": """
he skills that finance professionals need have evolved significantly over the past decade. Data availability, automation and advanced analytics, combined with increased business expectations, have transformed finance from a primarily control- and reporting-focused function into a business advisor. 
While foundational accounting and financial knowledge remain critical, success in today’s world of finance requires a broader, more strategic skill set.As outlined in AFP’s FP&A Handbook, the finance function’s main responsibility is to act as the steward of capital for the company. Financial analysis, planning, forecasting and budgeting remain essential to how finance brings its acumen to the business. However, the application of these skills has changed. Data fluency is now a core requirement, as finance professionals must be able to translate large, complex datasets into actionable insights.
“The ability to translate complex data into a clear business narrative is the single most valuable skill,” said Kavin Soni, Senior Financial Analyst at Google. “Providing a spreadsheet to business partners is rarely enough Artificial intelligence (AI) represents the continuation of advanced tools reshaping finance. Finance today (and tomorrow) demands AI literacy for analyzing unstructured data and enabling faster, more informed decision-making. For example, leading finance teams are generating more dynamic forecasts and scenario analyses by using AI models to integrate historical performance, external variables and real-time data.
"""

}

}

news_data = {
"market-high": {
"title": "Stock Market Hits Record High",
"category": "Market News",
"image": "news1.jpg",
"content": "Since today is March 12, 2026, the record high headline is actually a bit ironic because the markets are currently quite volatile due to global tensions. "
"However, for your project, I have drafted a professional summary based on the broader context of the Dow hitting major milestones recently (like 50,000) and the current daily fluctuations.The global equity markets reached a historic milestone this week as the Dow Jones Industrial Average surged past the 50,000 mark for the first time in history. "
"This rally was fueled by resilient corporate earnings and a massive 70% increase in AI infrastructure investments by tech giants like Microsoft and Alphabet.However, the momentum faced immediate pressure today as crude oil prices spiked above $100 per barrel following geopolitical disruptions in the Strait of Hormuz. While benchmark indices like the S&P 500 show long-term strength, "
"analysts warn of short-term volatility as investors weigh record-breaking valuations against rising energy costs and stagflation risks."
},

"rbi-policy": {
"title": "RBI Policy Update",
"category": "Economy",
"image": "news2.jpg",
"content": "The Reserve Bank of India kept the repo rate unchanged to maintain inflation control...In a strategic move to stabilize the economy, the Reserve Bank of India (RBI) has maintained the repo rate at 5.25% for the second consecutive meeting in 2026. Governor Sanjay Malhotra announced a neutral stance, "
"signaling that while inflation is under control at 2.1%, global geopolitical tensions require a cautious approach. To support the banking system, the RBI also announced Open Market Operation (OMO) purchases worth ₹1 lakh crore to infuse liquidity ahead of mid-month tax outflows. Additionally, a major consumer-friendly update was introduced: a new framework to compensate victims of digital fraud up to ₹25,000, "
"alongside a significant increase in the collateral-free loan limit for MSMEs from ₹10 lakh to ₹20 lakh.RBI had reduced Repo rate by 25 basis points in December 2025. RBI has revised outlook for CPI inflation in first Quarter of 2026-27 to 4 percent and second Quarter to 4.2 per cent. In December, the Central bank projected it at 3.9 per cent and 4.0 per cent, respectively."
},

"gold-rise": {
"title": "Gold Prices Rise",
"category": "Commodities",
"image": "news3.jpg",
"content": "Gold prices have witnessed an extraordinary rally this session, breaking through psychological resistance levels to trade near $2,450 per ounce (approximately ₹78,000 per 10 grams in domestic markets). This surge is primarily driven by a flight to safety as investors pivot away from volatile equity markets and a softening U.S. Dollar."
"Central banks across emerging markets have accelerated their bullion reserves, adding over 400 tonnes in the first quarter of 2026 alone, which has provided a solid floor for prices. Furthermore, cooling inflation data has heightened expectations that major central banks will soon begin a cycle of interest rate cuts; since gold is a non-yielding asset, lower interest rates significantly increase its attractiveness."
"Analysts suggest that if geopolitical tensions in energy-producing regions remain unresolved, gold could test the $2,600 mark by year-end. For retail investors, this price hike has led to a noticeable shift toward Digital Gold and Gold ETFs, as physical jewelry premiums reach record highs."
},

"startup-investment": {
"title": "Startup Investment Growth",
"category": "Startup Economy",
"image": "news4.jpg",
"content": "As of March 2026, the global startup ecosystem is moving away from growth-at-all-costs and into a phase of Selective Recalibration. While the total volume of deals has seen a slight moderation compared to the previous month, investment values remain robust, particularly in India, where private equity and venture capital investments hit a historic $60.7 billion over the past year."
"The primary driver for this growth is the massive concentration of capital in Artificial Intelligence (AI) and Deep Tech. Investors are no longer just looking for software apps; they are backing startups that build fundamental infrastructure, such as semiconductor design, RISC-V-based networking chips, and sovereign AI platforms. For instance, major recent deals include Coreworks.AI raising $5 million in seed funding and Advanced Machine Intelligence (AMI) securing over $1 billion in one of the largest seed rounds in European history."
"Beyond AI, Climate Tech and Fintech Infrastructure have emerged as high-conviction sectors. There is a noticeable shift toward B2B models—where startups solve complex industrial problems—over traditional B2C apps. Interestingly, Family Offices have become massive players in 2026, contributing over $2.5 billion to the tech ecosystem, providing startups with longer-term patient capital compared to traditional VC funds"
}
}

blogs = [
{
"id": "sip-strategy",
"title": "Why SIP is the Best Long-Term Strategy",
"summary": "A disciplined SIP investment can build long-term wealth through compounding and market consistency.",
"image": "news1.jpg",
"category": "Investing",
"read_time": "5 min read",
"content": "Systematic Investment Plans (SIPs) have become one of the most popular investment strategies for long-term wealth creation. Instead of investing a large amount at once, SIP allows investors to invest a fixed amount regularly in mutual funds. This disciplined approach helps investors develop consistent financial habits.\n\nOne of the biggest advantages of SIP investing is the power of compounding. Over time, the returns generated from your investments begin to earn additional returns. This snowball effect significantly increases wealth when investments are maintained for long periods such as 10 or 20 years.\n\nAnother major benefit of SIP is rupee cost averaging. Since markets fluctuate frequently, SIP investors automatically buy more units when prices are low and fewer units when prices are high. This reduces the risk of investing at the wrong time.\n\nSIP also makes investing accessible to beginners. Even small monthly investments like ₹500 or ₹1000 can grow into a significant corpus over time. This makes SIP an excellent strategy for students, young professionals, and anyone looking to build wealth gradually.\n\nFor long-term investors seeking financial stability, SIP remains one of the most reliable and simple investment strategies available."
},
{
"id": "investment-mistakes",
"title": "5 Common Investment Mistakes Beginners Should Avoid",
"summary": "Avoiding common mistakes can protect your money and help you grow wealth more effectively.",
"image": "news2.jpg",
"category": "Beginner Guide",
"read_time": "6 min read",
"content": "Many new investors enter the financial market with excitement but often make avoidable mistakes. Understanding these mistakes early can help protect your investments and improve long-term returns.\n\nOne common mistake is investing without proper research. Many people follow social media tips or friends' advice without understanding the fundamentals of the investment. This can lead to poor decisions and unnecessary losses.\n\nAnother major mistake is trying to time the market. Predicting market highs and lows consistently is extremely difficult even for experienced investors. Instead, a disciplined strategy such as SIP investing usually produces better results.\n\nLack of diversification is another problem beginners face. Investing all money into a single stock or asset increases risk. A balanced portfolio including stocks, mutual funds, and other assets can help reduce volatility.\n\nSuccessful investing requires patience, discipline, and continuous learning. Avoiding these common mistakes can help investors stay on the right path toward long-term financial growth."
},
{
"id": "balanced-portfolio",
"title": "How to Build a Balanced Investment Portfolio",
"summary": "Diversifying across multiple assets can reduce risk and improve long-term financial stability.",
"image": "news3.jpg",
"category": "Portfolio",
"read_time": "5 min read",
"content": "A balanced investment portfolio is essential for managing risk while generating consistent returns. Instead of putting all your money into a single asset, diversification spreads investments across different financial instruments.\n\nTypically, a well-balanced portfolio may include stocks, mutual funds, bonds, and gold. Stocks offer growth potential, while bonds provide stability and fixed income. Gold often acts as a hedge during economic uncertainty.\n\nAsset allocation is a key principle of portfolio management. Younger investors may prefer higher exposure to equities for growth, while older investors may choose safer assets for capital protection.\n\nRegular portfolio review is also important. As market conditions change, investors should rebalance their portfolios to maintain the desired asset allocation.\n\nA diversified portfolio helps investors stay protected during market volatility while continuing to grow wealth steadily over time."
},
{
"id": "emergency-fund",
"title": "Why Every Investor Needs an Emergency Fund",
"summary": "An emergency fund protects your financial stability during unexpected life events.",
"image": "news4.jpg",
"category": "Financial Planning",
"read_time": "4 min read",
"content": "Before starting any major investment journey, building an emergency fund is extremely important. An emergency fund is a reserve of money set aside to cover unexpected expenses such as medical emergencies, job loss, or urgent repairs.\n\nFinancial experts recommend saving at least three to six months of living expenses in an emergency fund. This ensures that short-term financial shocks do not force investors to sell long-term investments at the wrong time.\n\nEmergency funds should be kept in highly liquid and low-risk instruments such as savings accounts or liquid mutual funds. The goal is safety and accessibility rather than high returns.\n\nHaving an emergency fund provides peace of mind and financial security. It allows investors to stay committed to long-term investment plans without worrying about sudden financial disruptions.\n\nA strong financial foundation always begins with proper planning, and an emergency fund is one of the most important steps."
},
{
"id": "power-of-compounding",
"title": "The Power of Compounding in Long-Term Investing",
"summary": "Compounding allows investors to grow wealth exponentially over long investment periods.",
"image": "news5.jpg",
"category": "Wealth Building",
"read_time": "5 min read",
"content": "Compounding is one of the most powerful concepts in finance. It refers to the process where the returns generated by an investment begin to generate additional returns over time.\n\nFor example, when an investment earns interest or returns, those earnings are reinvested. In the next cycle, the investor earns returns not only on the original investment but also on the accumulated gains.\n\nThe longer the investment period, the stronger the compounding effect becomes. Even modest returns can grow significantly when investments are held for long durations.\n\nStarting early is the key to maximizing the benefits of compounding. Investors who begin investing in their twenties often accumulate far greater wealth compared to those who start later.\n\nCompounding rewards patience and consistency. By staying invested and reinvesting returns, investors can build substantial wealth over time."
}
]
tips_list = [
"Start investing early to benefit from long-term compounding.",
"Always diversify your investments to reduce risk.",
"Build an emergency fund before investing aggressively.",
"Avoid emotional decisions during market volatility.",
"Review your investment portfolio every 6 months.",
"Invest consistently instead of timing the market.",
"Focus on long-term goals instead of short-term market noise."
]

videos = [
{
"id": "sip-basics",
"title": "SIP Investment Basics",
"thumbnail": "sip_video.jpg",
"duration": "16:38",
"category": "sip",
"youtube": "https://www.youtube.com/embed/-ZAy9pSSbxg"
},

{
"id": "stock-market",
"title": "Stock Market for Beginners",
"thumbnail": "stock_video.jpg",
"duration": "23:06",
"category": "Stocks",
"youtube": "https://www.youtube.com/embed/3UF0ymVdYLA"
},

{
"id": "mutual-funds",
"title": "Mutual Funds Explained",
"thumbnail": "mutual_video.jpg",
"duration": "20:42",
"category": "Mutual Funds",
"youtube": "https://www.youtube.com/embed/JMV4XuuodPE"
},

{
"id": "gold-investing",
"title": "Gold Investment Strategy",
"thumbnail": "gold_video.jpg",
"duration": "23:43",
"category": "Commodities",
"youtube": "https://www.youtube.com/embed/XrgWZQFouhE"
},
{
"id": "swp-basics",
"title": "SWP Investment Basics",
"thumbnail": "swp_video.jpg",
"duration": "16:38",
"category": "Mutual Funds",
"youtube": "https://www.youtube.com/embed/UHk2YF0TK10&t"
},
{
"id": "teen-basics",
"title": "How To Invest For Teenagers In India? Investing Ideas For Beginners",
"thumbnail": "teen_video.jpg",
"duration": "11:39",
"category": "Beginner",
"youtube": "https://www.youtube.com/embed/TvDgncoLcMk"
}
]
# ---------------- DATABASE CONNECTION ----------------
def get_db_connection():
    return pymysql.connect(
        host=app.config['MYSQL_HOST'],
        user=app.config['MYSQL_USER'],
        password=app.config['MYSQL_PASSWORD'],
        database=app.config['MYSQL_DB'],
        cursorclass=pymysql.cursors.DictCursor
    )

# ---------------- HOME ----------------
@app.route('/')
def home():
    return render_template('landing.html')

def get_investment_universe():
    return [

        # ================= EQUITY MUTUAL FUNDS =================
        {
            "name": "Equity Mutual Funds",
            "risk": "Medium",
            "pros": "Diversification, professional management, long-term wealth creation",
            "cons": "Market risk, expense ratio applicable",
            "strategies": [
                {
                    "type": "SIP – Large & Flexi Cap",
                    "min_duration": 5,
                    "expected_return": "12-14%",
                    "assets": [
                        "Axis Bluechip Fund",
                        "Mirae Asset Large Cap",
                        "SBI Bluechip Fund",
                        "HDFC Flexi Cap",
                        "Parag Parikh Flexi Cap",
                        "ICICI Prudential Bluechip",
                        "Kotak Bluechip",
                        "UTI Flexi Cap",
                        "DSP Large Cap",
                        "Canara Robeco Bluechip"
                    ]
                }
            ]
        },

        # ================= ELSS =================
        {
            "name": "ELSS (Tax Saving Funds)",
            "risk": "Medium",
            "pros": "Tax benefit under 80C, equity growth potential",
            "cons": "3-year lock-in",
            "strategies": [
                {
                    "type": "ELSS Growth Strategy",
                    "min_duration": 3,
                    "expected_return": "12-15%",
                    "assets": [
                        "Axis Long Term Equity",
                        "Mirae Asset Tax Saver",
                        "Canara Robeco ELSS",
                        "DSP Tax Saver",
                        "ICICI Tax Saver",
                        "HDFC Tax Saver",
                        "SBI Long Term Equity",
                        "UTI ELSS",
                        "Quant Tax Plan",
                        "Aditya Birla Tax Relief"
                    ]
                }
            ]
        },

        # ================= DIRECT STOCKS =================
        {
            "name": "Direct Equity Stocks",
            "risk": "High",
            "pros": "High growth potential, ownership in companies",
            "cons": "High volatility, requires monitoring",
            "strategies": [
                {
                    "type": "Large Cap Growth Portfolio",
                    "min_duration": 7,
                    "expected_return": "15-20%",
                    "assets": [
                        "TCS", "Infosys", "Reliance Industries",
                        "HDFC Bank", "ICICI Bank",
                        "L&T", "Asian Paints",
                        "Titan", "Bharti Airtel",
                        "Maruti Suzuki"
                    ]
                }
            ]
        },

        # ================= INDEX ETFs =================
        {
            "name": "Index ETFs",
            "risk": "Medium",
            "pros": "Low cost, passive investing",
            "cons": "Market risk, tracking error",
            "strategies": [
                {
                    "type": "Nifty / Sensex ETF Strategy",
                    "min_duration": 5,
                    "expected_return": "11-13%",
                    "assets": [
                        "Nippon Nifty ETF",
                        "SBI Nifty ETF",
                        "UTI Nifty ETF",
                        "ICICI Nifty ETF",
                        "HDFC Sensex ETF",
                        "Kotak Nifty ETF",
                        "Aditya Birla Nifty ETF",
                        "Axis Nifty ETF",
                        "Motilal Oswal Nifty ETF",
                        "DSP Nifty ETF"
                    ]
                }
            ]
        },

        # ================= HYBRID FUNDS =================
        {
            "name": "Hybrid Funds",
            "risk": "Medium",
            "pros": "Equity + Debt balance, moderate volatility",
            "cons": "Lower return than pure equity",
            "strategies": [
                {
                    "type": "Balanced Advantage Strategy",
                    "min_duration": 4,
                    "expected_return": "10-12%",
                    "assets": [
                        "HDFC Balanced Advantage",
                        "ICICI Balanced Advantage",
                        "SBI Equity Hybrid",
                        "Kotak Hybrid",
                        "Axis Hybrid",
                        "Aditya Birla Hybrid",
                        "DSP Equity Hybrid",
                        "UTI Hybrid",
                        "Tata Hybrid",
                        "Canara Robeco Hybrid"
                    ]
                }
            ]
        },

        # ================= DEBT FUNDS =================
        {
            "name": "Debt Mutual Funds",
            "risk": "Low",
            "pros": "Stable returns, lower volatility",
            "cons": "Interest rate risk",
            "strategies": [
                {
                    "type": "Short Duration Debt Strategy",
                    "min_duration": 2,
                    "expected_return": "7-9%",
                    "assets": [
                        "SBI Short Term Debt",
                        "HDFC Short Term Debt",
                        "ICICI Short Term Fund",
                        "Axis Short Term",
                        "Kotak Debt Fund",
                        "Aditya Birla Debt",
                        "UTI Bond Fund",
                        "DSP Bond Fund",
                        "Tata Debt Fund",
                        "Franklin India Debt"
                    ]
                }
            ]
        },

        # ================= GOLD =================
        {
            "name": "Gold Investment",
            "risk": "Low",
            "pros": "Inflation hedge, portfolio diversification",
            "cons": "No regular income",
            "strategies": [
                {
                    "type": "SGB & Gold ETF Strategy",
                    "min_duration": 3,
                    "expected_return": "6-8%",
                    "assets": [
                        "SGB Series 2023 I",
                        "SGB Series 2023 II",
                        "Nippon Gold ETF",
                        "HDFC Gold ETF",
                        "SBI Gold ETF",
                        "ICICI Gold ETF",
                        "Axis Gold ETF",
                        "Kotak Gold ETF",
                        "UTI Gold ETF",
                        "Aditya Birla Gold ETF"
                    ]
                }
            ]
        },

        # ================= FIXED DEPOSIT =================
        {
            "name": "Fixed Deposits",
            "risk": "Low",
            "pros": "Guaranteed returns, capital protection",
            "cons": "Lower return than equity",
            "strategies": [
                {
                    "type": "Bank FD Strategy",
                    "min_duration": 1,
                    "expected_return": "6-7%",
                    "assets": [
                        "SBI FD", "HDFC FD", "ICICI FD",
                        "Axis FD", "PNB FD",
                        "Bank of Baroda FD", "Kotak FD",
                        "IDFC First FD", "Union Bank FD",
                        "Canara Bank FD"
                    ]
                }
            ]
        },

        # ================= NPS =================
        {
            "name": "National Pension System (NPS)",
            "risk": "Medium",
            "pros": "Retirement focused, tax benefits",
            "cons": "Long lock-in till retirement",
            "strategies": [
                {
                    "type": "Active Choice Strategy",
                    "min_duration": 10,
                    "expected_return": "9-11%",
                    "assets": [
                        "SBI Pension Fund",
                        "UTI Pension Fund",
                        "HDFC Pension Fund",
                        "ICICI Pension Fund",
                        "Kotak Pension Fund",
                        "LIC Pension Fund",
                        "Aditya Birla Pension Fund",
                        "Tata Pension Fund",
                        "Axis Pension Fund",
                        "Max Life Pension Fund"
                    ]
                }
            ]
        }

    ]
@app.route('/')
def landing():
    return render_template('landing.html')
# ---------------- DASHBOARD ----------------
@app.route('/dashboard')
def dashboard():

    if 'user_id' not in session:
        return redirect(url_for('login'))

    # ✅ USE ONLY ONE CONNECTION METHOD
    connection = get_db_connection()
    cursor = connection.cursor(pymysql.cursors.DictCursor)

    # ==============================
    # GET FINANCIAL PROFILE
    # ==============================
    cursor.execute("""
        SELECT * FROM user_financial_profile
        WHERE user_id=%s
        ORDER BY id DESC LIMIT 1
    """, (session['user_id'],))
    profile = cursor.fetchone()

    # ==============================
# GET SELECTED PLAN FROM DATABASE
# ==============================
    cursor.execute("""
    SELECT * FROM user_selected_plan
    WHERE user_id = %s
    ORDER BY id DESC
    LIMIT 1
""", (session['user_id'],))

    selected_plan = cursor.fetchone()

    # Keys MUST match asset["name"] values in get_investment_universe() exactly
    plan_popularity = {
    "Equity Mutual Funds": 68,
    "ELSS (Tax Saving Funds)": 41,
    "Hybrid Funds": 57,
    "Debt Mutual Funds": 35,
    "Gold Investment": 49,
    "Fixed Deposits": 62,
    "National Pension System (NPS)": 44
    }

    recommended = session.get("recommended_plans", [])

# Fallback: if session is empty, re-derive top 3 from DB profile
    if not recommended and profile:
        income = float(profile['monthly_income'])
        savings = float(profile['monthly_savings'])
        risk = profile['risk_level']
        duration = int(profile['duration_years'])
        savings_ratio = savings / income
        universe = get_investment_universe()
        ranked = []
        for asset in universe:
            score = 0
            if asset["risk"] == risk:
                score += 40
            elif risk == "High":
                score += 30
            elif risk == "Medium":
                score += 20
            else:
                score += 10
            for strategy in asset["strategies"]:
                if duration >= strategy["min_duration"]:
                    score += 30
                    break
            if savings_ratio >= 0.3:
                score += 20
            elif savings_ratio >= 0.2:
                score += 15
            else:
                score += 10
            asset["score"] = score
            ranked.append(asset)
        ranked = sorted(ranked, key=lambda x: x["score"], reverse=True)
        recommended = [a["name"] for a in ranked[:3]]
        session["recommended_plans"] = recommended  # re-persist

# Direct exact lookup — no fuzzy matching needed
    chart_labels = []
    chart_values = []
    for plan_name in recommended:
        if plan_name in plan_popularity:
            chart_labels.append(plan_name)
            chart_values.append(plan_popularity[plan_name])
    # ==============================
    # GET LATEST GOAL
    # ==============================
    cursor.execute("""
        SELECT * FROM goals
        WHERE user_id = %s
        ORDER BY id DESC
        LIMIT 1
    """, (session['user_id'],))
    goal = cursor.fetchone()
    print("GOAL DATA:", goal)
    # ==============================
    # AUTO MARK COMPLETED BOOKINGS
    # ==============================
    cursor.execute("""
        UPDATE advisor_bookings
        SET status = 'Completed'
        WHERE user_id = %s
        AND status = 'Upcoming'
        AND STR_TO_DATE(CONCAT(booking_date,' ',booking_time), '%%Y-%%m-%%d %%h:%%i %%p') < NOW()
    """, (session['user_id'],))

    connection.commit()

    # ==============================
    # GET BOOKINGS
    # ==============================
    cursor.execute("""
        SELECT id, advisor_name, booking_date, 
               booking_time, mode, status
        FROM advisor_bookings
        WHERE user_id = %s
        ORDER BY booking_date ASC
    """, (session['user_id'],))
    bookings = cursor.fetchall()    

    if not profile:
        cursor.close()
        connection.close()
        return redirect(url_for('financial_profile'))

    monthly_income = float(profile['monthly_income'])
    monthly_savings = float(profile['monthly_savings'])
    years = int(profile['duration_years'])

    # -------- Get Assets From Universe --------
    recommended_assets = []
    expected_return = 0.10
    strategy = None

    if selected_plan:

        universe = get_investment_universe()

    for asset in universe:

        if asset["name"] == selected_plan["category_name"]:

            strategy = asset["strategies"][0]

            expected_return = float(
                strategy["expected_return"].split("-")[0]
            ) / 100

            for asset_name in strategy["assets"]:
                recommended_assets.append({
                    "name": asset_name,
                    "strategy": strategy["type"],
                    "expected_return": strategy["expected_return"],
                    "risk": asset["risk"],
                    "min_duration": strategy["min_duration"]
                })

            break

    # -------- Financial Health --------
    savings_ratio = monthly_savings / monthly_income

    if savings_ratio >= 0.3:
        health_score = 85
        health_status = "Excellent"
    elif savings_ratio >= 0.2:
        health_score = 70
        health_status = "Good"
    else:
        health_score = 50
        health_status = "Needs Improvement"

    # -------- Pie Allocation (Dynamic) --------
    allocation = [40, 30, 20, 10]
    # -------- Growth Projection --------
    growth_data = []
    goal_target_line = []
    total = 0

    projection_years = goal['years'] if goal else years
    target_amount    = goal['goal_amount'] if goal else 0

# FIX: use the SIP and rate the user actually set in the Goal Planner
    sip_to_use  = float(goal['monthly_sip'])      if goal else monthly_savings
    rate_to_use = float(goal['expected_return'])  if goal else expected_return

    for year in range(1, projection_years + 1):
        total = (total + sip_to_use * 12) * (1 + rate_to_use)
        growth_data.append(int(total))
        goal_target_line.append(int(target_amount))

    return render_template(
    "dashboard.html",
    user_name=session['user_name'],
    profile=profile,
    selected_plan=selected_plan,
    health_score=health_score,
    health_status=health_status,
    allocation=allocation,
    growth_data=growth_data,
    goal_target_line=goal_target_line,
    recommended_assets=recommended_assets,
    bookings=bookings,
    goal=goal,
    chart_labels=chart_labels,
    chart_values=chart_values
)
   
# ---------------- REGISTER ----------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = bcrypt.generate_password_hash(
            request.form['password']
        ).decode('utf-8')

        connection = get_db_connection()
        cursor = connection.cursor()

        # Duplicate email check
        cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        existing_user = cursor.fetchone()

        if existing_user:
            cursor.close()
            connection.close()
            return render_template("register.html", error="Email already registered!")

        cursor.execute(
            "INSERT INTO users(name,email,password) VALUES(%s,%s,%s)",
            (name, email, password)
        )

        connection.commit()
        cursor.close()
        connection.close()

        return redirect(url_for('login'))

    return render_template('register.html')

# ---------------- FINANCIAL PROFILE ----------------
@app.route('/financial_profile', methods=['GET', 'POST'])
def financial_profile():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        age = request.form['age']
        income = request.form['income']
        savings = request.form['savings']
        risk = request.form['risk']
        goal = request.form['goal']
        duration = request.form['duration']

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO user_financial_profile
            (user_id, age, monthly_income, monthly_savings, risk_level, goal_type, duration_years)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (session['user_id'], age, income, savings, risk, goal, duration))

        connection.commit()
        cursor.close()
        connection.close()

        return redirect(url_for('recommendation'))

    return render_template('financial_profile.html')

# ---------------- RECOMMENDATION ----------------

@app.route('/recommendation')
def recommendation():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM user_financial_profile
        WHERE user_id=%s
        ORDER BY id DESC LIMIT 1
    """, (session['user_id'],))

    profile = cursor.fetchone()
    cursor.close()
    connection.close()

    if not profile:
        return redirect(url_for('financial_profile'))

    income = float(profile['monthly_income'])
    savings = float(profile['monthly_savings'])
    risk = profile['risk_level']
    duration = int(profile['duration_years'])

    savings_ratio = savings / income

    universe = get_investment_universe()

    ranked = []

    for asset in universe:
        score = 0

        # Risk scoring
        if asset["risk"] == risk:
            score += 40
        elif risk == "High":
            score += 30
        elif risk == "Medium":
            score += 20
        else:
            score += 10

        # Duration scoring
        for strategy in asset["strategies"]:
            if duration >= strategy["min_duration"]:
                score += 30
                selected_strategy = strategy
                break
            else:
                selected_strategy = asset["strategies"][0]

        # Savings scoring
        if savings_ratio >= 0.3:
            score += 20
        elif savings_ratio >= 0.2:
            score += 15
        else:
            score += 10

        asset_copy = asset.copy()
        asset_copy["score"] = score
        asset_copy["strategy"] = selected_strategy
        ranked.append(asset_copy)

    ranked = sorted(ranked, key=lambda x: x["score"], reverse=True)

    top_3 = ranked[:3]
    session["recommended_plans"] = [asset["name"] for asset in top_3]
    return render_template("recommendation.html", plans=top_3)

# ---------------- SELECT PLAN ----------------

@app.route('/select_plan/<int:plan_index>')
def select_plan(plan_index):

    if 'user_id' not in session:
        return redirect(url_for('login'))

    connection = get_db_connection()
    cursor = connection.cursor(pymysql.cursors.DictCursor)

    # Get latest financial profile
    cursor.execute("""
        SELECT * FROM user_financial_profile
        WHERE user_id=%s
        ORDER BY id DESC LIMIT 1
    """, (session['user_id'],))

    profile = cursor.fetchone()

    if not profile:
        return redirect(url_for('financial_profile'))

    income = float(profile['monthly_income'])
    savings = float(profile['monthly_savings'])
    risk = profile['risk_level']
    duration = int(profile['duration_years'])

    savings_ratio = savings / income

    universe = get_investment_universe()
    ranked = []

    for asset in universe:
        score = 0

        # Risk scoring
        if asset["risk"] == risk:
            score += 40
        elif risk == "High":
            score += 30
        elif risk == "Medium":
            score += 20
        else:
            score += 10

        # Duration scoring
        for strategy in asset["strategies"]:
            if duration >= strategy["min_duration"]:
                score += 30
                selected_strategy = strategy
                break
            else:
                selected_strategy = asset["strategies"][0]

        # Savings scoring
        if savings_ratio >= 0.3:
            score += 20
        elif savings_ratio >= 0.2:
            score += 15
        else:
            score += 10

        asset_copy = asset.copy()
        asset_copy["score"] = score
        asset_copy["strategy"] = selected_strategy
        ranked.append(asset_copy)

    ranked = sorted(ranked, key=lambda x: x["score"], reverse=True)
    top_3 = ranked[:3]

    if plan_index >= len(top_3):
        return redirect(url_for('recommendation'))

    selected = top_3[plan_index]

    # Delete old plan (optional but clean)
    cursor.execute("""
        DELETE FROM user_selected_plan
        WHERE user_id = %s
    """, (session['user_id'],))

    # Insert selected plan
    cursor.execute("""
        INSERT INTO user_selected_plan
        (user_id, category_name, strategy_name, expected_return, risk_level)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        session['user_id'],
        selected["name"],
        selected["strategy"]["type"],
        float(selected["strategy"]["expected_return"].split('-')[0].replace('%','')),
        selected["risk"]
    ))

    connection.commit()
    cursor.close()
    connection.close()

    return redirect(url_for('dashboard'))
# ---------------- Goal Plan ----------------
@app.route('/goal_planner')
def goal_planner():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM user_financial_profile
        WHERE user_id=%s
        ORDER BY id DESC LIMIT 1
    """, (session['user_id'],))

    profile = cursor.fetchone()
    cursor.close()
    connection.close()

    if not profile:
        return redirect(url_for('financial_profile'))

    return render_template("goal_planner.html", profile=profile)
#---------------Goal Result-------------
@app.route('/goal_result', methods=['POST'])
def goal_result():

    # =========================
    # GET FORM DATA
    # =========================
    goal_type = request.form['goal_type']
    goal_amount = float(request.form['goal_amount'])
    years = int(request.form['years'])
    monthly_sip = float(request.form['monthly_sip'])

    enable_topup = request.form.get("enable_topup")
    topup_percent = float(request.form.get("topup_percent", 0))

    selected_plan = session.get('selected_plan')
    universe = get_investment_universe()

    expected_return = 0.10

    if selected_plan:
        for asset in universe:
            if asset["name"] == selected_plan:
                strategy = asset["strategies"][0]
                expected_return = float(
                    strategy["expected_return"].split('-')[0]
                ) / 100
                break

    # =========================
    # PROJECTION CALCULATION
    # =========================
    total = 0
    growth_data = []
    current_sip = monthly_sip

    for year in range(1, years + 1):
        total = (total + current_sip * 12) * (1 + expected_return)
        growth_data.append(int(total))

        if enable_topup:
            current_sip = current_sip * (1 + topup_percent / 100)

    projected_value = growth_data[-1]
    progress_percent = (projected_value / goal_amount) * 100
    shortfall = goal_amount - projected_value

    # =========================
    # DELAY CALCULATION
    # =========================
    if projected_value < goal_amount:
        delay_years = 0
        temp_value = projected_value

        while temp_value < goal_amount:
            temp_value = (temp_value + monthly_sip * 12) * 1.12
            delay_years += 1
    else:
        delay_years = 0
    
    # =========================
# TOPUP CALCULATION
# =========================

    topup_value = projected_value

    if enable_topup:

        sip = monthly_sip
        total = 0
        rate = expected_return

        for i in range(years):
            total = (total + sip * 12) * (1 + rate)
            sip = sip * (1 + topup_percent / 100)

        topup_value = total
    # =========================
    # REQUIRED SIP
    # =========================
    rate = expected_return
    required_sip = goal_amount / (((1 + rate) ** years - 1) / rate)
    required_sip = required_sip / 12

    # =========================
    # SAVE TO DATABASE
    # =========================
    user_id = session['user_id']

    connection = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="smartinvest"
)

    cursor = connection.cursor()

    cursor.execute("""
INSERT INTO goals (
user_id,
goal_type,
goal_amount,
years,
monthly_sip,
projected_value,
progress_percent,
required_sip,
shortfall,
delay_years,
enable_topup,
topup_percent,
expected_return
)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
""",(
session['user_id'],
goal_type,
goal_amount,
years,
monthly_sip,
projected_value,
progress_percent,
required_sip,
shortfall,
delay_years,
bool(enable_topup),
topup_percent,
expected_return
))

    connection.commit()
    cursor.close()
    connection.close()

    # =========================
    # SHOW RESULT PAGE
    # =========================
    return render_template(
        "goal_result.html",
        goal_type=goal_type,
        goal_amount=goal_amount,
        projected_value=projected_value,
        progress_percent=progress_percent,
        shortfall=shortfall,
        required_sip=int(required_sip),
        monthly_sip=monthly_sip,
        growth_data=growth_data,
        delay_years=delay_years,
        enable_topup=enable_topup,
        topup_percent=topup_percent,
        topup_value=topup_value
    )

@app.route('/view_goal/<int:goal_id>')
def view_goal(goal_id):

    if 'user_id' not in session:
        return redirect(url_for('login'))

    connection = get_db_connection()
    cursor = connection.cursor(pymysql.cursors.DictCursor)

    cursor.execute("""
        SELECT * FROM goals
        WHERE id = %s AND user_id = %s
    """, (goal_id, session['user_id']))

    goal = cursor.fetchone()

    cursor.close()
    connection.close()

    if not goal:
        return redirect(url_for('dashboard'))

    # =========================
    # REBUILD CALCULATED VALUES
    # =========================

    goal_amount = float(goal['goal_amount'])
    years = int(goal['years'])
    monthly_sip = float(goal['monthly_sip'])
    expected_return = goal.get('expected_return')

    if expected_return is None:
        expected_return = 0.10   # default 10%
    else:
        expected_return = float(expected_return)

    total = 0
    growth_data = []

    for year in range(1, years + 1):
        total = (total + monthly_sip * 12) * (1 + expected_return)
        growth_data.append(int(total))

    projected_value = growth_data[-1]
    progress_percent = (projected_value / goal_amount) * 100
    shortfall = goal_amount - projected_value

    # Required SIP
    rate = expected_return
    required_sip = goal_amount / (((1 + rate) ** years - 1) / rate)
    required_sip = required_sip / 12

    return render_template(
        "goal_result.html",
        goal_type=goal['goal_type'],
        goal_amount=goal_amount,
        projected_value=projected_value,
        progress_percent=progress_percent,
        shortfall=shortfall,
        required_sip=int(required_sip),
        monthly_sip=monthly_sip,
        growth_data=growth_data,
        delay_years=0,
        enable_topup=None,
        topup_percent=0
    )

#--------------Advisor---------------
@app.route('/advisor_list')
def advisor_list():
    return render_template("advisor_list.html")

@app.route('/book_advisor/<advisor_name>/<specialization>')
def book_advisor(advisor_name, specialization):
    return render_template("book_advisor.html",
                           advisor_name=advisor_name,
                           specialization=specialization)

@app.route('/confirm_booking', methods=['POST'])
def confirm_booking():

    user_id = session['user_id']
    advisor_name = request.form['advisor_name']
    specialization = request.form['specialization']
    booking_date = request.form['booking_date']
    booking_time = request.form['booking_time']
    mode = request.form['mode']

    connection = pymysql.connect(
        host=app.config['MYSQL_HOST'],
        user=app.config['MYSQL_USER'],
        password=app.config['MYSQL_PASSWORD'],
        database=app.config['MYSQL_DB']
    )

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO advisor_bookings 
        (user_id, advisor_name, specialization, booking_date, booking_time, mode)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (user_id, advisor_name, specialization,
          booking_date, booking_time, mode))

    connection.commit()
    cursor.close()
    connection.close()

    return render_template("booking_success.html",
                           advisor_name=advisor_name,
                           booking_date=booking_date,
                           booking_time=booking_time,
                           mode=mode)

@app.route('/cancel_booking/<int:booking_id>')
def cancel_booking(booking_id):

    connection = pymysql.connect(
        host=app.config['MYSQL_HOST'],
        user=app.config['MYSQL_USER'],
        password=app.config['MYSQL_PASSWORD'],
        database=app.config['MYSQL_DB']
    )

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE advisor_bookings
        SET status = 'Cancelled'
        WHERE id = %s AND user_id = %s
    """, (booking_id, session['user_id']))

    connection.commit()
    cursor.close()
    connection.close()

    return redirect(url_for('dashboard'))

@app.route('/delete_booking/<int:booking_id>')
def delete_booking(booking_id):

    connection = pymysql.connect(
        host=app.config['MYSQL_HOST'],
        user=app.config['MYSQL_USER'],
        password=app.config['MYSQL_PASSWORD'],
        database=app.config['MYSQL_DB']
    )

    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM advisor_bookings
        WHERE id = %s AND user_id = %s
    """, (booking_id, session['user_id']))

    connection.commit()
    cursor.close()
    connection.close()

    return redirect(url_for('dashboard'))

@app.route('/reschedule_booking/<int:booking_id>', methods=['GET', 'POST'])
def reschedule_booking(booking_id):

    connection = pymysql.connect(
        host=app.config['MYSQL_HOST'],
        user=app.config['MYSQL_USER'],
        password=app.config['MYSQL_PASSWORD'],
        database=app.config['MYSQL_DB']
    )

    cursor = connection.cursor(pymysql.cursors.DictCursor)

    if request.method == 'POST':
        new_date = request.form['booking_date']
        new_time = request.form['booking_time']

        cursor.execute("""
            UPDATE advisor_bookings
            SET booking_date=%s,
                booking_time=%s,
                status='Upcoming'
            WHERE id=%s AND user_id=%s
        """, (new_date, new_time, booking_id, session['user_id']))

        connection.commit()
        cursor.close()
        connection.close()

        return redirect(url_for('dashboard'))

    cursor.execute("""
        SELECT * FROM advisor_bookings
        WHERE id=%s AND user_id=%s
    """, (booking_id, session['user_id']))

    booking = cursor.fetchone()
    cursor.close()
    connection.close()

    return render_template("reschedule_booking.html", booking=booking)

#----------Calculators---------
@app.route("/calculators")
def calculators():
    return render_template("calculators.html")

#-----------Finance hub------------
@app.route("/finance_hub")
def finance_hub():

    tip_of_day = random.choice(tips_list)

    return render_template(
        "finance_hub.html",
        tip=tip_of_day
    )

'''@app.route("/blog/<slug>")
def blog(slug):

    blogs = {

        "sip-wealth": {
            "title": "How SIP Builds Long-Term Wealth",
            "content": "SIP allows investors to invest small amounts regularly and benefit from compounding..."
        },

        "mutual-fund-guide": {
            "title": "Mutual Funds for Beginners",
            "content": "Mutual funds pool money from many investors and invest in diversified assets..."
        },

        "tax-saving": {
            "title": "Top Tax Saving Investments",
            "content": "Options like ELSS, PPF, and NPS can help investors reduce tax liability..."
        },

        "stock-basics": {
            "title": "Stock Market Basics",
            "content": "The stock market allows investors to buy shares of companies..."
        }

    }

    blog = blogs.get(slug)

    return render_template(
        "blog_detail.html",
        title=blog["title"],
        content=blog["content"]
    )'''

#-----------news,blog,articles-----------
@app.route("/finance/articles")
def finance_articles():
    return render_template("finance_articles.html")

@app.route("/finance/tips")
def finance_tips():
    return render_template("finance_tips.html")

@app.route("/finance_news")
def finance_news():
    return render_template("finance_news.html")

@app.route("/finance_blogs")
def finance_blogs():
    return render_template("finance_blogs.html", blogs=blogs)

@app.route("/market")
def market():
    return render_template("market.html")

@app.route("/learn")
def learn():
    return render_template("learn.html", videos=videos)

@app.route("/article/<article_id>")
def article(article_id):

    article = articles.get(article_id)

    if article:
        return render_template("article.html", article=article)

    return "Article not found"

@app.route("/news/<id>")
def read_news(id):
    article = news_data.get(id)
    return render_template("article.html", article=article)

@app.route("/blog/<blog_id>")
def blog_page(blog_id):

    blog_data = None

    for b in blogs:
        if b["id"] == blog_id:
            blog_data = b
            break

    if blog_data is None:
        return "Blog not found", 404

    return render_template("blog.html", blog=blog_data)

@app.route("/learn/<video_id>")
def watch_video(video_id):

    video = next((v for v in videos if v["id"] == video_id), None)

    if video is None:
        return "Video not found", 404

    return render_template("video.html", video=video)
#----------Articles sub---------------
@app.route("/article/sip-wealth")
def article_sip():
    return render_template("article_sip.html")

@app.route("/article/mutual-funds")
def article_mutual():
    return render_template("article_mutualfund.html")

@app.route("/article/tax-saving")
def article_tax():
    return render_template("article_tax.html")
# ---------------- LOGIN ----------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cursor.fetchone()
        cursor.close()
        connection.close()

        if user and bcrypt.check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            return redirect(url_for('dashboard'))

        return render_template("login.html", error="Invalid email or password")

    return render_template('login.html')

# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
