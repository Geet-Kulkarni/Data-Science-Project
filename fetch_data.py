import pandas as pd
import numpy as np
import os

# ─────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────
WINDOW_BEFORE = 7   # days before disaster to get "before price"
WINDOW_AFTER  = 7   # days after disaster to get "after price"

SECTOR_MAP = {
    "RELIANCE.NS"  : ("Reliance",   "Oil & Gas"),
    "INFY.NS"      : ("Infosys",    "IT"),
    "HDFCBANK.NS"  : ("HDFC Bank",  "Banking"),
    "TATAMOTORS.NS": ("Tata Motors","Automobile"),
}

# ─────────────────────────────────────────────
# LOAD DISASTER DATA
# ─────────────────────────────────────────────
def load_disasters():
    df = pd.read_csv("disaster_data.csv")

    # Keep only useful columns
    df = df[["Year", "Event", "Country", "Type", "Date"]].copy()

    # Build a proper datetime from Year + Date (take first date if range given)
    def parse_date(row):
        try:
            date_str = str(row["Date"]).split("–")[0].split("-")[0].strip()
            # Remove footnote numbers like [17]
            date_str = ''.join(filter(lambda c: not c.startswith('['), date_str.split('['))[:1])
            full = f"{date_str} {int(row['Year'])}"
            return pd.to_datetime(full, format="%B %d %Y", errors="coerce")
        except:
            return pd.NaT

    df["Disaster_Date"] = df.apply(parse_date, axis=1)
    df = df.dropna(subset=["Disaster_Date"])

    # Simplify disaster type
    def simplify_type(t):
        t = str(t).lower()
        if "earthquake" in t and "tsunami" in t: return "earthquake + tsunami"
        if "earthquake" in t:  return "earthquake"
        if "tsunami" in t:     return "tsunami"
        if "cyclone" in t or "hurricane" in t or "typhoon" in t: return "cyclone"
        if "flood" in t:       return "flood"
        if "heat" in t:        return "heatwave"
        if "landslide" in t or "mudslide" in t: return "landslide"
        return "other"

    df["Type"] = df["Type"].apply(simplify_type)
    df = df[df["Type"] != "other"]   # drop events with no clear type

    return df.reset_index(drop=True)


# ─────────────────────────────────────────────
# LOAD STOCK DATA
# ─────────────────────────────────────────────
def load_stocks():
    df = pd.read_csv("stock_data.csv")
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date", "Close"])
    df = df.sort_values(["Company", "Date"]).reset_index(drop=True)
    return df


# ─────────────────────────────────────────────
# GET PRICE NEAR A DATE (nearest available trading day)
# ─────────────────────────────────────────────
def get_price(stock_df, company, target_date, direction="before", window=7):
    sub = stock_df[stock_df["Company"] == company].copy()
    if direction == "before":
        candidates = sub[sub["Date"] <= target_date].tail(window)
    else:
        candidates = sub[sub["Date"] >= target_date].head(window)

    if candidates.empty:
        return np.nan
    return round(candidates["Close"].iloc[-1 if direction == "before" else 0], 2)


# ─────────────────────────────────────────────
# CLASSIFY IMPACT
# ─────────────────────────────────────────────
def classify_impact(change_pct):
    if change_pct <= -5:  return "High"
    if change_pct <= -2:  return "Medium"
    return "Low"


# ─────────────────────────────────────────────
# MAIN — BUILD DATASET
# ─────────────────────────────────────────────
def build_dataset():
    print("📂 Loading data...")
    disasters = load_disasters()
    stocks    = load_stocks()

    # Get date range covered by stock data
    stock_min = stocks["Date"].min()
    stock_max = stocks["Date"].max()

    print(f"   Stock data range : {stock_min.date()} → {stock_max.date()}")
    print(f"   Disasters loaded : {len(disasters)}")
    print(f"   Companies        : {stocks['Company'].nunique()}")

    rows = []

    for _, dis in disasters.iterrows():
        d_date = dis["Disaster_Date"]

        # Only process disasters within stock data range
        if not (stock_min <= d_date <= stock_max):
            continue

        for ticker, (company_name, sector) in SECTOR_MAP.items():
            before = get_price(stocks, ticker, d_date, "before", WINDOW_BEFORE)
            after  = get_price(stocks, ticker, d_date, "after",  WINDOW_AFTER)

            if pd.isna(before) or pd.isna(after) or before == 0:
                continue

            change = round(((after - before) / before) * 100, 2)
            impact = classify_impact(change)

            rows.append({
                "Company"      : company_name,
                "Sector"       : sector,
                "Disaster"     : dis["Event"],
                "Type"         : dis["Type"],
                "Location"     : dis["Country"],
                "Disaster_Date": d_date.date(),
                "Before_Price" : before,
                "After_Price"  : after,
                "Change (%)"   : change,
                "Impact"       : impact,
            })

    result = pd.DataFrame(rows)
    result = result.sort_values(["Company", "Disaster_Date"]).reset_index(drop=True)

    out_path = os.path.join("data", "auto_generated_dataset.csv")
    os.makedirs("data", exist_ok=True)
    result.to_csv(out_path, index=False)

    print(f"\n✅ Dataset created → {out_path}")
    print(f"   Total records : {len(result)}")
    print(f"   Companies     : {result['Company'].nunique()}")
    print(f"   Disasters     : {result['Disaster'].nunique()}")
    print(f"   Date range    : {result['Disaster_Date'].min()} → {result['Disaster_Date'].max()}")
    print("\n📊 Impact breakdown:")
    print(result["Impact"].value_counts().to_string())

    return result


if __name__ == "__main__":
    build_dataset()
