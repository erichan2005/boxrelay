import hashlib
import hmac


def sign(secret, timestamp, body):
    message = str(timestamp).encode() + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, timestamp, body, signature, now):
    return hmac.compare_digest(sign(secret, timestamp, body), signature) and now - timestamp <= 300


if __name__ == "__main__":
    secret = b"professor-oak"
    body = b"Pikachu moved from Box 1 to Box 2"
    print(sign(secret, 1000, body))
    print(sign(secret, 1001, body))


