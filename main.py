
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# STEP 1: Notes folder ka path
NOTES_FOLDER = Path("notes")


# STEP 2: Saari notes files read karna
def load_notes():

    notes = {}

    for file_path in NOTES_FOLDER.glob("*.txt"):

        content = file_path.read_text(encoding="utf-8")

        notes[file_path.name] = content

    return notes


# STEP 3: Search function
def search_notes(query, notes):

    if not query.strip():
        print("Please enter a search query.")
        return

    if not notes:
        print("No notes found.")
        return

    # Notes ke text ki list
    note_names = list(notes.keys())
    note_contents = list(notes.values())

    # Notes aur query ko ek saath rakhna
    documents = note_contents + [query]

    # TF-IDF calculate karna
    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    # Last row search query ki hai
    query_vector = tfidf_matrix[-1]

    # Baaki rows notes ki hain
    notes_vectors = tfidf_matrix[:-1]

    # Similarity calculate karna
    scores = cosine_similarity(
        query_vector,
        notes_vectors
    ).flatten()

    # Score aur note name ko pair karna
    results = list(zip(note_names, scores))

    # Highest score pehle
    results.sort(key=lambda item: item[1], reverse=True)

    # Results display karna
    print("\n===== SMART NOTES SEARCH =====")

    found = False

    for note_name, score in results:

        if score > 0:

            found = True

            print(f"\nNote: {note_name}")
            print(f"Match Score: {score:.4f}")

            print("Content:")
            print(notes[note_name])

    if not found:
        print("No relevant notes found.")


# STEP 4: Main program
def main():

    notes = load_notes()

    print("===== SMART NOTES SEARCH =====")
    print(f"Total Notes: {len(notes)}")

    while True:

        query = input("\nEnter your search (or exit): ")

        if query.lower().strip() == "exit":
            print("Goodbye!")
            break

        search_notes(query, notes)


# STEP 5: Program start
if __name__ == "__main__":
    main()
