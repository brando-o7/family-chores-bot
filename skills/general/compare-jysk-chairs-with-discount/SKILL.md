---
name: compare-jysk-chairs-with-discount
description: Compare JYSK chairs with discount
version: 1.0.0
category: general
tags: [product-comparison, price-comparison, jysk, office-chairs, discount]
status: draft
confidence: 0.35
source: learned
owner: admin
created: "2026-06-09T18:02:15Z"
---

## When to Use

User wanted to compare four office chairs from JYSK, factoring in a 20% employee discount, to make a purchase decision.

## Procedure

1. Ask the user for a list of product URLs and the discount percentage (if any).
2. For each URL, scrape or fetch the product page to extract price, rating, and relevant features (e.g., back material).
3. Apply the discount to each listed price.
4. Organize the data into a comparison table (columns: product name, discounted price, rating, key features).
5. Present the table to the user with a brief summary or recommendation. Fetched product details (price, rating, key features) from each URL, applied the discount, and presented a side-by-side comparison table.
