import jwt
import uuid

from task1.models import Profile
from django.conf import settings
from datetime import datetime, timedelta, timezone
from .redis_client import redis_client


def generate_access_token(profile):
    payload = {
        "profile_id": profile.id,
        "username": profile.username,
        "token_type": "access",
        "exp": datetime.now(timezone.utc) + timedelta(minutes=1)
    }
    token = jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm="HS256"
    )
    return token


def generate_refresh_token(profile):
    payload = {
        "profile_id": profile.id,
        "username": profile.username,
        "token_type": "refresh",
        "jti": str(uuid.uuid4()),
        "exp": datetime.now(timezone.utc) + timedelta(minutes=3)
    }

    token = jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm="HS256"
    )

    return token


def decode_token(token):
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=["HS256"]
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise ValueError("Token has expired")
    except jwt.InvalidTokenError:
        raise ValueError("Invalid token")


def store_refresh_token(payload):
    jti = payload["jti"]
    profile_id = payload["profile_id"]
    redis_key = f"refresh:{jti}"
    redis_client.set(
        redis_key,
        profile_id,
        ex=7 * 24 * 60 * 60
    )


def validate_refresh_token(token):
    try:
        payload = decode_token(token)
        if payload.get("token_type") != "refresh":
            raise ValueError("Not a refresh token")
        jti = payload.get("jti")
        profile_id = payload.get("profile_id")
        if not jti or not profile_id:
            raise ValueError("Invalid token payload")
        redis_key = f"refresh:{jti}"
        stored_profile_id = redis_client.get(redis_key)
        if stored_profile_id is None:
            raise ValueError("Refresh token revoked or expired")
        if int(stored_profile_id) != int(profile_id):
            raise ValueError("Profile mismatch")
        return payload

    except (ValueError, TypeError):
        raise ValueError("Invalid or inactive refresh token")


def consume_refresh_token(payload):
    jti = payload["jti"]
    profile_id = str(payload["profile_id"])
    redis_key = f"refresh:{jti}"
    script = """
    if redis.call("GET", KEYS[1]) == ARGV[1] then
        return redis.call("DEL", KEYS[1])
    else
        return 0
    end
    """
    result = redis_client.eval(
        script,
        1,
        redis_key,
        profile_id
    )
    if result == 0:
        raise ValueError("Refresh token already used or revoked")
    return True


def rotate_refresh_token(old_refresh_token):
    # 1. Validate the old refresh token
    payload = validate_refresh_token(old_refresh_token)
    # 2. Consume the old refresh token
    consume_refresh_token(payload)
    # 3. Generate a new access token
    profile = Profile.objects.get(id=payload["profile_id"])
    new_access_token = generate_access_token(profile)
    # 4. Generate a new refresh token
    new_refresh_token = generate_refresh_token(profile)
    # 5. Decode the new refresh token
    new_payload = decode_token(new_refresh_token)
    # 6. Store the new refresh token in Redis
    store_refresh_token(new_payload)
    # 7. Return both tokens
    return {
        "access": new_access_token,
        "refresh": new_refresh_token
    }