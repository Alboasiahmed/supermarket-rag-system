# Grocery Shopping Assistant

## The problem

Shoppers often want to check something before visiting a grocery store: do they sell it, what does it cost, what can I use instead? Finding out usually means calling or going in, and staff end up answering the same questions again and again.

A normal search box doesn't help much. The same item can go by different names (toor dal, arhar dal, split pigeon peas), people misspell things, and product names in a store's system are often abbreviated or written in capitals. Someone asking "what do I need to make dal?" gets nothing at all.

## What I'm building

A chatbot that answers these questions in plain English. It uses retrieval-augmented generation (RAG): it searches the product catalogue first, then writes an answer using only what it found. If something isn't there, it should say so instead of making it up.

I'm also building tests that score how often it finds the right products and gives accurate answers, so I can tell whether a change actually improves it.

It's still early, so there isn't much to try yet. It uses stock data from a real grocery store, which isn't included in this repository.

## Results so far

Before trying to improve anything, I wanted to know how well plain search by meaning does. I test it on 34 questions, including Hindi names, typos and recipes.

Right now it scores 0.636 on recall@5, which means it finds about 64% of the right products it could fit in its top 5. Its MRR is 0.627. That measures how high the first right product shows up, and 1.0 would mean it's always at the top.

I haven't scored questions about things the store doesn't sell yet, and I've kept another 20 questions aside for a final check.

