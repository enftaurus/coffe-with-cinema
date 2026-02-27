from fastapi import FastAPI,Request,Response,HTTPException
import os
from supabase import create_client, Client
from dotenv import load_dotenv
load_dotenv()

app=FastAPI()
supabase_url=os.getenv("SUPABASE_URL")
supabase_key=os.getenv("SUPABASE_KEY")
if not supabase_url or not supabase_key:
    raise ValueError("SUPABASE_URL and SUPABASE_KEY environment variables must be set")
try:
    supabase: Client = create_client(supabase_url, supabase_key)
    print("db connection establisghed")
except Exception as e:
    print(f"Error connecting to Supabase: {e}")
    raise HTTPException(status_code=500, detail="Database connection error")
api_key=os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable must be set")
else :print("gemini api key found")