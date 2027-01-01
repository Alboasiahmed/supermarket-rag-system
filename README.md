# Grocery Shopping Assistant

**[Try the live demo](https://swagat-website.alboasiahmed.workers.dev)**: open the site and choose "Ask the store". The first answer can take about 20 seconds if nobody has used it for a while.

## The problem

Shoppers often want to check something before visiting a grocery store: do they sell it, what does it cost, what can I use instead? Finding out usually means calling or going in, and staff end up answering the same questions again and again.

A normal search box doesn't help much. The same item can go by different names (toor dal, arhar dal, split pigeon peas), people misspell things, and product names in a store's system are often abbreviated or written in capitals. Someone asking "what do I need to make dal?" gets nothing at all.

## What it does

A chatbot that answers these questions in plain English. It uses retrieval-augmented generation (RAG): it searches the product catalogue first, then writes an answer using only what it found. If something isn't there, it's told to say so instead of making it up.

I also built tests that score how often it finds the right products and gives accurate answers, so I can tell whether a change actually improves it.

It uses stock data from a real grocery store, which isn't included in this repository.

## How it works

1. The question goes through three searches: one by meaning, one for exact words and one for spelling mistakes.
2. The three lists are merged into one.
3. The model gets the top 20 products, picks the ones that fit and writes a short reply.
4. The chatbot sends back the reply with up to 5 products. Their prices come straight from the database. The model never sees them, so it can't make one up.

If the model fails, the shopper still gets the search results. Each visitor can ask 10 questions a minute, which keeps the cost down.

It's built with Python, FastAPI, PostgreSQL with pgvector, and OpenAI.

## Search results

I test search on 34 questions, including typos, recipes and items people know by another name. I look at two numbers. Recall@5 is how many of the right products show up in the top 5. MRR is how high up the first right one is, and 1.0 would mean it's always first.

I started with search by meaning only, which got 0.636 for recall@5 and 0.627 for MRR.

Then I added two more searches, one that matches exact words and one that handles spelling mistakes, and merged all three. That got recall@5 up to 0.693 and MRR up to 0.691. It's only 34 questions, so I don't want to read too much into it, but it did get better.

Matching exact words did badly on its own (0.147 for both). It needs every word in the question to be in the product name, so it found nothing at all for 29 of the 34.

The biggest problem then was when someone used a different name for an item than the store does. The merged search got none of those 8 questions right, so I wrote a list of names that mean the same thing.

My first try added those names to the products, and it made things worse: the merged search dropped to 0.675 and 0.676. When I looked into it, a few things had gone wrong. Lots of products got extra words, which watered down their short names, and some additions were just wrong. Makki atta is corn flour, but it was being labelled wheat flour.

So I put the products back the way they were and add the extra names to the question instead. That got the merged search to 0.764 for recall@5 and 0.789 for MRR. A few more names later took it to 0.775 and 0.819, the best so far. I should be upfront that I added some names after seeing which questions were failing, so these scores are probably a bit kind.

I kept another 20 questions aside and ran them once, at the very end. 17 of them could be scored, because the other 3 ask for things the store doesn't sell. The merged search got 0.753 for recall@5 and 0.835 for MRR, close to my practice scores, so the gains held up on questions I hadn't used for tuning. It's a small set, so I treat it as a good sign and not as proof. The right products for each question were matched by name, so a few may be missing.

I also planned to add reranking and product categories, but left them out so I could finish the chatbot in time.

## How good are the answers?

Finding the right products is only half of it, because the chatbot still has to pick from them and write a reply. So I ran 30 questions through the whole thing and had an AI mark each answer on two things: were the products right, and was the reply true? An answer only passes if both are.

The first version passed 22 of 30. The latest one marked this way passed 25, and 29 of the 30 replies were true. Since then I've made two small prompt changes, for questions about prices and about what the store sells, and the 30 haven't been marked again. This is what I tried:

- **Stricter instructions for the model** didn't help (21 of 30), so I took them out.
- **More names for the same item and a stronger model** got it to 27. The first model kept offering a different brand when the one asked for wasn't in stock.
- **Letting the model choose from 20 products instead of 5** brought it down to 25, but I kept it. The chatbot was often missing things the store does sell, and that happened far less. On 15 new questions, it went from about 11.5 right to 14.

## Speed and cost

I timed the same 30 questions on my laptop, asking one at a time. An answer took 1.46 seconds on average, and the slowest took 2.76. It cost about 8 cents per 100 questions, using OpenAI's prices in December 2026.

## Tests and CI/CD

Every push runs a code check and 42 tests on GitHub Actions, using an empty test database. If they all pass on the main branch, a Docker image is built and published.

I [broke a test on purpose](https://github.com/Alboasiahmed/supermarket-rag-system/pull/1) to make sure it works. The checks failed and nothing was published.

## Limits

- It doesn't know what's on the shelf right now, only what the store sells and the price.
- Product names are all it has to go on, so it can't really answer things like which pickle is mild, or most dietary questions.
- It sometimes adds a product that's close but not quite right.
- Some questions with a price limit go wrong. "Cheapest atta below 3" says the store doesn't stock it.
- It can give a different answer to the same question.

## How to run it

You need Docker, uv, an OpenAI key and your own product file. The store's data isn't included.

1. Copy `.env.example` to `.env` and fill it in. The user and database name are both `grocery`, and the password is the same in both places.
2. Save a tab-separated file as `data/raw/Stock.txt` with the columns `Barcode`, `Description`, `Sell` (the price) and `Inactive` (1 for products no longer sold).
3. Run:

```
uv sync
docker compose up -d
uv run python -m supermarket_rag_system.apply_schema
uv run python -m supermarket_rag_system.load_db
uv run python -m supermarket_rag_system.embedding
uv run uvicorn supermarket_rag_system.api:app
```

Then open http://127.0.0.1:8000/docs and try the `/chat` endpoint.
