from flask import Flask, render_template, request, session
import hashlib

app = Flask(__name__)
app.secret_key = "secret_key_for_dev"

# -----------------------------
# Blockchain storage
# -----------------------------
blockchain = []

# Helper functions

# Merkle Tree Functions

def build_merkle_root(hash_list):
    if not hash_list:
        return None

    current_level = hash_list.copy()

    while len(current_level) > 1:
        next_level = []

        for i in range(0, len(current_level), 2):
            left = current_level[i]
            right = current_level[i + 1] if i + 1 < len(current_level) else left
            combined = left + right
            next_level.append(hash_data(combined))

        current_level = next_level

    return current_level[0]

def hash_data(data: str) -> str:
    return hashlib.sha256(data.encode()).hexdigest()


def create_block(candidate: str, prev_hash: str) -> dict:
    candidate_hash = hash_data(candidate)
    block_hash = hash_data(candidate_hash + prev_hash)

    return {
        "candidate_hash": candidate_hash,
        "prev_hash": prev_hash,
        "block_hash": block_hash
    }


def verify_blockchain() -> bool:
    for i in range(len(blockchain)):
        block = blockchain[i]

        expected_prev = "0" if i == 0 else blockchain[i - 1]["block_hash"]
        recomputed_block_hash = hash_data(
            block["candidate_hash"] + expected_prev
        )

        if block["prev_hash"] != expected_prev:
            return False

        if block["block_hash"] != recomputed_block_hash:
            return False

    return True

# -----------------------------
# Routes
# -----------------------------
@app.route("/", methods=["GET"])
def home():
    if session.get("voted"):
        return "You have already voted."
    return render_template("index.html")


@app.route("/vote", methods=["POST"])
def vote():
    if session.get("voted"):
        return "Duplicate voting detected."

    candidate = request.form.get("candidate")
    prev_hash = blockchain[-1]["block_hash"] if blockchain else "0"

    block = create_block(candidate, prev_hash)
    blockchain.append(block)

    session["voted"] = True
    return "Vote recorded securely."



@app.route("/results")
def results():
    integrity_status = verify_blockchain()
    vote_hashes = [block["candidate_hash"] for block in blockchain]
    merkle_root = build_merkle_root(vote_hashes)

    return render_template(
        "results.html",
        votes=blockchain,
        integrity=integrity_status,
        merkle_root=merkle_root
    )


@app.route("/verify")
def verify():
    if verify_blockchain():
        return "Blockchain integrity: OK"
    else:
        return "Blockchain integrity: FAILED"

@app.route("/merkle")
def merkle():
    vote_hashes = [block["candidate_hash"] for block in blockchain]
    root = build_merkle_root(vote_hashes)

    if root:
        return f"Merkle Root: {root}"
    else:
        return "No votes yet."




# -----------------------------
# Run server
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5001)
