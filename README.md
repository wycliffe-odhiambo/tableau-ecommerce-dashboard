# 🛒 Kenya E-commerce Sales Dashboard (Tableau)

**Tools:** Tableau Public · calculated fields · LOD expressions · maps · dashboard actions

An interactive Tableau dashboard for an online store that sells across 9 Kenyan counties (2024–2025). It answers: **where do sales come from, which products make money, and where do discounts and returns eat into profit?**

> Data is **simulated** (`data/generate_data.py`) for portfolio use. 3,385 orders, KES 16.8M sales.

**Live dashboard:** _add your Tableau Public link here_

## Key insights
- **Nairobi drives a third of sales** (33%), followed by Mombasa (15%) and Kiambu (12%).
- **M-Pesa is 70% of payments**, so mobile-money checkout is the priority.
- **Discounts cut margin hard:** 26% margin at full price, 14% at a 20% discount.
- **Fashion has the most returns** (10% vs 2–4% for other categories).
- **November–December** is the peak season.

## Build guide (about 1–2 hours in Tableau Public)
1. **Connect** to `data/ecommerce_orders_kenya.csv`. Set `latitude`/`longitude` to geographic roles.
2. **Calculated fields**
   - `Profit Margin` = `SUM([profit_kes]) / SUM([sales_kes])`
   - `Return Rate` = `AVG([returned])`
   - `Discount Band` = `IF [discount] = 0 THEN "No discount" ELSEIF [discount] <= 0.1 THEN "5–10%" ELSE "20%" END`
   - `Avg Order Value` = `SUM([sales_kes]) / COUNTD([order_id])`
   - `County Share` (LOD) = `SUM([sales_kes]) / TOTAL(SUM([sales_kes]))`
3. **Sheets**
   - KPI cards: Sales, Profit, Margin, Orders, Avg Order Value
   - Map: county bubbles sized by sales, coloured by margin
   - Line: monthly sales, 2024 vs 2025
   - Bar: profit margin by category, coloured by return rate
   - Bar: margin by discount band
   - Donut/bar: payment method mix
4. **Dashboard:** add filters for year, channel and category; set the map as a filter action for the other sheets.
5. **Publish** to Tableau Public and paste the link above and on the portfolio site.

## Dataset fields
`order_id, order_date, county, latitude, longitude, category, channel, payment, quantity, discount, sales_kes, profit_kes, delivery_days, returned`
