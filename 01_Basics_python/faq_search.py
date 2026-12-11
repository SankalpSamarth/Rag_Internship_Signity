import json
def load_knowledge_base(filename):
    
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: could not find {filename}. Is it in this folder?")
        return []
    except json.JSONDecodeError:
        print(f"Error: {filename} is not valid JSON. Check for typos.")
        return []

def search_faqs(faqs, user_query):
    """Return all FAQ entries that share a keyword with the query."""
    query_words = user_query.strip().lower().split()
    results = []
    for faq in faqs:
        question_text = faq["question"].lower()
        for word in query_words:
            if len(word) > 3 and word in question_text:
                results.append(faq)
                break 
    return results

# ----- main program -----
faqs = load_knowledge_base("faqs.json")
print(f"Knowledge base loaded: {len(faqs)} entries.")
print("Ask me about our company! (type 'bye' to quit)\n")
while True:
    query = input("You: ").strip()
    if query.lower() == "bye":
        print("Bot: Goodbye!")
        break
    matches = search_faqs(faqs, query)
    if len(matches) == 0:
        print("Bot: Sorry, I couldn't find anything about that.\n")
    else:
        print(f"Bot: I found {len(matches)} relevant answer(s):")
        for faq in matches:
            print(f" Q: {faq['question']}")
            print(f" A: {faq['answer']}\n")