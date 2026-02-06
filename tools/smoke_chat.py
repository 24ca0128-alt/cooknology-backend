import argparse
import base64
import json
import os
import sys
import requests

def file_to_data_url(path: str) -> str:
      ext = os.path.splitext(path)[1].lower().replace(".", "")
      if ext not in {"jpg", "jpeg", "png"}:
            ext = "jpeg"
      mime = "image/png" if ext == "png" else "image/jpeg"

      with open(path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("utf-8")
      return f"data:{mime};base64,{b64}"

def post_json(url: str, payload: dict, headers: dict | None = None):
      return requests.post(url, json=payload, headers=headers, timeout=30)


def main():
      ap = argparse.ArgumentParser()
      ap.add_argument("--base", default="http://127.0.0.1:5000", help="API base URL")
      ap.add_argument("--email", default="test@example.com ")
      ap.add_argument("--password", default="test1234")
      ap.add_argument("--username", default="testuser")
      ap.add_argument("--message", default="chicken curry")
      ap.add_argument("--image", default=None, help="Optional image path")
      args = ap.parse_args()

      base = args.base.rstrip("/")

      signup_url = f"{base}/auth/signup"
      login_url = f"{base}/auth/login"
      chat_url = f"{base}/chat"

      token = None

      r = post_json(signup_url, {"email": args.email, "password": args.password, "username": args.username})
      if r.status_code in (200, 201):
            token = (r.json() or {}).get("token")
            print("signup ok")
      else:
            print("signup failed: ", r.status_code, r.text[:200])
            r2 = post_json(login_url, {"email": args.email, "password": args.password})
            if r2.status_code in (200, 201):
                  token = (r2.json() or {}).get("token")
                  print("login ok")
            else:
                  print("login failed:", r2.status_code, r2.text[:200])
                  sys.exit(1)
            
      if not token:
            print("token missing from auth response")
            sys.exit(1)

      image_data = None
      if args.image:
            image_data = file_to_data_url(args.image)
      
      payload = {
            "message": args.message,
            "image": image_data,
            "offset": 0
      }

      headers = {"Authorization": f"Bearer {token}"}
      rc = post_json(chat_url, payload, headers=headers)

      print("status: ", rc.status_code)

      try:
            print(json.dumps(rc.json(), indent=2, ensure_ascii=False))
      except Exception:
            print(rc.text[:1000])

if __name__ == "__main__":
      main()