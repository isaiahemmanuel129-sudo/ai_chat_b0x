from config import messages

try:
    docs = list(messages.find())

    print(f"Number of documents: {len(docs)}")

    for doc in docs:
        print(doc)

except Exception as e:
    print(e)