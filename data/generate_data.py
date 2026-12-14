"""SIMULATED online-store orders across Kenyan counties (portfolio data, not a real company)."""
import numpy as np, pandas as pd
rng = np.random.default_rng(11)
counties = {"Nairobi":(-1.286,36.817,.34),"Mombasa":(-4.043,39.668,.13),"Kiambu":(-1.171,36.835,.12),
            "Nakuru":(-0.303,36.080,.10),"Kisumu":(-0.092,34.768,.09),"Uasin Gishu":(0.514,35.270,.08),
            "Machakos":(-1.517,37.263,.07),"Nyeri":(-0.420,36.947,.04),"Laikipia":(0.020,37.073,.03)}
cats = {"Electronics":(6500,.18),"Fashion":(1800,.42),"Home & Kitchen":(2600,.30),"Beauty":(1200,.38),"Groceries":(900,.15)}
names=list(counties); p=[counties[c][2] for c in names]
rows=[]
for i in range(5000):
    c=names[rng.choice(len(names),p=p)]; cat=list(cats)[rng.choice(5,p=[.18,.27,.2,.15,.2])]
    d=pd.Timestamp("2024-01-01")+pd.Timedelta(days=int(rng.integers(0,731)))
    boost=1.6 if d.month in (11,12) else 1.0
    if rng.random()>min(1,boost*0.62): continue
    price=round(cats[cat][0]*rng.lognormal(0,.35),0); qty=int(rng.integers(1,4))
    disc=rng.choice([0,0,0,.05,.1,.2]); sales=round(price*qty*(1-disc),0)
    rows.append(dict(order_id=f"ORD{i:05d}",order_date=d.date(),county=c,latitude=counties[c][0],longitude=counties[c][1],
        category=cat,channel=rng.choice(["Web","App","WhatsApp"],p=[.4,.45,.15]),
        payment=rng.choice(["M-Pesa","Card","Cash on Delivery"],p=[.7,.18,.12]),
        quantity=qty,discount=disc,sales_kes=sales,profit_kes=round(sales*cats[cat][1]-price*qty*disc*.5,0),
        delivery_days=int(max(1,rng.normal(2 if c in("Nairobi","Kiambu") else 4,1.2))),
        returned=int(rng.random()<(.12 if cat=="Fashion" else .04))))
pd.DataFrame(rows).to_csv("data/ecommerce_orders_kenya.csv",index=False); print(len(rows))
