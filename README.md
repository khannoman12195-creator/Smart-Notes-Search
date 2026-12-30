<<<<<<< HEAD
# Smart Notes Search 🔍

A Python-based smart note searching system that searches multiple text files and ranks them based on relevance using TF-IDF and Cosine Similarity.

## Features

- Search across multiple text files.
- TF-IDF-based word importance calculation.
- Rare words receive higher importance.
- Cosine Similarity for relevance scoring.
- Automatically ranks matching notes.
- Displays matching note content.
- Supports multiple searches.

## Technologies Used

- Python
- Scikit-learn
- TF-IDF
- Cosine Similarity
- File Handling

## Project Structure

```text
Smart_Notes_Search/
├── main.py
├── requirements.txt
├── README.md
└── notes/
    ├── python.txt
    ├── genai.txt
    ├── machine_learning.txt
    └── interview.txt
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the project:

```bash
python main.py
```

## How It Works

1. Reads all text files from the notes folder.
2. Converts text into TF-IDF numerical vectors.
3. Compares the search query with all notes using Cosine Similarity.
4. Calculates relevance scores.
5. Displays matching notes in descending order of relevance.

## Example Search

```text
Enter your search (or exit): Python functions
```

## Future Improvements

- Add, update and delete notes.
- Search history.
- Highlight matching keywords.
- Semantic search support.
- Top 3 relevant search results.

## Author

Khan Noman
=======
# Smart-Notes-Search
>>>>>>> e84a3a9cc516de61d3f43ce2edc7515d0da170b2
