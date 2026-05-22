from flask import Flask, request, jsonify
from flask_cors import CORS
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Flask app
app = Flask(__name__)
CORS(app)

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Sports knowledge base
documents = [

    # Cricket
    "Virat Kohli is one of the best batsmen in cricket.",
    "MS Dhoni is famous for captaincy and finishing skills.",
    "Jasprit Bumrah is known for fast bowling accuracy.",
    "MRF cricket bats are powerful and good for aggressive batsmen.",

    # Football
    "Cristiano Ronaldo is famous for goal scoring.",
    "Lionel Messi is known for dribbling and playmaking.",
    "Nike football shoes are beginner friendly.",
    "Puma football shoes are lightweight and comfortable.",

    # Badminton
    "Yonex badminton rackets are lightweight and durable.",

    # Fitness
    "Daily cardio improves stamina.",
    "Protein helps muscle recovery after workouts.",
    "Stretching before sports reduces injury risk."
]

# Convert documents into embeddings
embeddings = model.encode(documents)

# Create FAISS vector database
dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

# Add vectors
index.add(np.array(embeddings))

# Main API
@app.route('/ask', methods=['POST'])
def ask():

    # Get user question
    data = request.json
    question = data['question'].lower()

    # Convert question into vector
    question_embedding = model.encode([question])

    # Search related documents
    k = 3

    distances, indices = index.search(
        np.array(question_embedding),
        k
    )

    # Retrieve matching data
    retrieved_docs = [
        documents[i]
        for i in indices[0]
    ]

    # Intelligent Answer Generation

    answer = ""

    # Cricket captain
    if "captain" in question and "cricket" in question:

        answer = (
            "🏆 MS Dhoni is considered one of the greatest cricket captains "
            "because of his calm leadership, finishing ability, "
            "and multiple ICC trophies."
        )

    # Best batsman
    elif "best batsman" in question:

        answer = (
            "🏏 Virat Kohli is considered one of the best modern batsmen "
            "due to his consistency and chasing ability."
        )

    # Football player
    elif "football player" in question or "best football player" in question:

        answer = (
            "⚽ Lionel Messi and Cristiano Ronaldo are considered "
            "two of the greatest football players of all time."
        )

    # Football shoes
    elif "football shoes" in question or "shoe" in question:

        answer = (
            "👟 Nike and Puma football shoes are lightweight, "
            "comfortable, and beginner friendly."
        )

    # Cricket bat
    elif "bat" in question:

        answer = (
            "🏏 MRF cricket bats are powerful and suitable "
            "for aggressive batsmen."
        )

    # Fitness
    elif "fitness" in question or "workout" in question:

        answer = (
            "💪 Daily cardio, stretching, and protein-rich food "
            "help improve sports fitness and stamina."
        )

    # Badminton
    elif "badminton" in question or "racket" in question:

        answer = (
            "🏸 Yonex badminton rackets are lightweight, durable, "
            "and beginner friendly."
        )

    # Default RAG Response
    else:

        answer = "🏆 PlayMaker GPT Response:\n\n"

        for doc in retrieved_docs:
            answer += "✅ " + doc + "\n"

    # Return answer
    return jsonify({
        "answer": answer
    })

# Run Flask
if __name__ == '__main__':
    app.run(debug=True)