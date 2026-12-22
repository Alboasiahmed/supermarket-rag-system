# Grocery Shopping Assistant

## The problem

Shoppers often want to check something before visiting a grocery store: do they sell it, what does it cost, what can I use instead? Finding out usually means calling or going in, and staff end up answering the same questions again and again.

A normal search box doesn't help much. The same item can go by different names (toor dal, arhar dal, split pigeon peas), people misspell things, and product names in a store's system are often abbreviated or written in capitals. Someone asking "what do I need to make dal?" gets nothing at all.

## What I'm building

A chatbot that answers these questions in plain English. It uses retrieval-augmented generation (RAG): it searches the product catalogue first, then writes an answer using only what it found. If something isn't there, it should say so instead of making it up.

I'm also building tests that score how often it finds the right products and gives accurate answers, so I can tell whether a change actually improves it.

It's still early, so there isn't much to try yet. It uses stock data from a real grocery store, which isn't included in this repository.

## Results so far

I test search on 34 questions, including typos, recipes and items people know by another name. I look at two numbers. Recall@5 is how many of the right products show up in the top 5. MRR is how high up the first right one is, and 1.0 would mean it's always first.

I started with search by meaning only, which got 0.636 for recall@5 and 0.627 for MRR.

Then I added two more searches, one that matches exact words and one that handles spelling mistakes, and merged all three. That got recall@5 up to 0.693 and MRR up to 0.691. It's only 34 questions, so I don't want to read too much into it, but it did get better.

Matching exact words did badly on its own (0.147 for both). It needs every word in the question to be in the product name, so it found nothing at all for 29 of the 34.

The biggest problem then was when someone used a different name for an item than the store does. The merged search got none of those 8 questions right, so I wrote a list of names that mean the same thing.

My first try added those names to the products, and it made things worse: the merged search dropped to 0.675 and 0.676. When I looked into it, a few things had gone wrong. Lots of products got extra words, which watered down their short names, and some additions were just wrong. Makki atta is corn flour, but it was being labelled wheat flour.

So I put the products back the way they were and add the extra names to the question instead. That got the merged search to 0.764 for recall@5 and 0.789 for MRR. A few more names later took it to 0.775 and 0.819, the best so far. I should be upfront that I added some names after seeing which questions were failing, so these scores are probably a bit kind.

I've kept another 20 questions aside for a final check. They'll show whether the gain holds up. I also planned to add reranking and product categories, but left them out so I could finish the chatbot in time.

## How good are the answers?

Finding the right products is only half of it, because the chatbot still has to pick from them and write a reply. So I ran 30 questions through the whole thing and had each answer marked twice: were the products right, and was the reply true? An answer only passes if both are.

The first version passed 22 of 30. The current one passes 25, and 29 of the 30 replies were true. This is what I tried:

- **Stricter instructions for the model** didn't help (21 of 30), so I took them out.
- **More names for the same item and a stronger model** got it to 27. The first model kept offering a different brand when the one asked for wasn't in stock.
- **Letting the model choose from 20 products instead of 5** brought it down to 25, but I kept it. The chatbot was often missing things the store does sell, and that happened far less. On 15 new questions, it went from about 11.5 right to 14.

It still makes mistakes. It sometimes adds a product that's close but not quite right, and it struggles with things a product name doesn't say, like whether a pickle is mild. It can also give a different answer to the same question.

## Speed and cost

I timed the same 30 questions on my laptop, asking one at a time. An answer took 1.46 seconds on average, and the slowest took 2.76. It cost about 8 cents per 100 questions, using OpenAI's prices in December 2026.