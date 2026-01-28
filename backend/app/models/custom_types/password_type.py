from string import ascii_lowercase, ascii_uppercase, digits, punctuation
from pydantic import SecretStr
from pydantic_core import core_schema
import bcrypt

ALLOWED_PUNCT = set(punctuation)
ALLOWED_CHARS = set(ascii_lowercase + ascii_uppercase + digits) | ALLOWED_PUNCT


class Password(SecretStr):
    """
    Pydantic Password type with validation
    """
    @classmethod
    def validate(cls, value, info):
        # field_value ist already SecretStr
        if isinstance(value, cls):
            return value

        if not (8 <= len(value) <= 128):
            raise ValueError("Password must have length between 8 and 128 chars")

        if not any(c in ascii_lowercase for c in value):
            raise ValueError("Password must contain a lower case letter")

        if not any(c in ascii_uppercase for c in value):
            raise ValueError("Password must contain an upper case letter")

        if not any(c in digits for c in value):
            raise ValueError("Password must contain a digit")

        if not any(c in ALLOWED_PUNCT for c in value):
            raise ValueError(
                "Password must contain one of: " + "".join(sorted(ALLOWED_PUNCT))
            )

        invalid = [c for c in value if c not in ALLOWED_CHARS]
        if invalid:
            raise ValueError(
                "Password contains invalid characters: "
                + ", ".join(sorted(set(invalid)))
            )
        return cls(value)

    @classmethod
    def __get_pydantic_core_schema__(cls, source, handler) -> core_schema.CoreSchema:
        return core_schema.with_info_before_validator_function(
            cls.validate,
            handler.generate_schema(SecretStr),
            field_name=handler.field_name,
        )

    # Hash it self using bcrypt
    def hash_password(self):
        raw = self.get_secret_value().encode("utf-8")
        self = bcrypt.hashpw(raw, bcrypt.gensalt()).decode("utf-8")
