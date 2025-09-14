import os
from dotenv import load_dotenv
from supabase import create_client, Client
from flask import Flask , render_template , request , jsonify

app = Flask(__name__)

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

@app.route("/")
def index():
    return "Hello, Supabase!"

@app.route("/users")
def users():
    response = supabase.table("users").select("*").execute()
    return jsonify(response.data)

if __name__ == "__main__":
    app.run(debug=True)