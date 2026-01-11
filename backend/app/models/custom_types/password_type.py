from string import ascii_lowercase, ascii_uppercase, digits, punctuation
from pydantic import SecretStr
import bcrypt

ALLOWED_PUNCT = set(punctuation)
ALLOWED_CHARS = set(ascii_lowercase + ascii_uppercase + digits) | ALLOWED_PUNCT

class Password(SecretStr):
    """
    A Datatype that represents a secure Password and returns a hashed representation
    """

    @classmethod
    def __get_validators__(cls):
        # one or more validators may be yielded which will be called in the
        # order to validate the input, each validator will receive as an input
        # the value returned from the previous validator
        yield cls.validate

    @classmethod
    def validate(cls, password):
        if not isinstance(password, str):
            raise TypeError('string required')
    
        if not 8 >=len(password) <= 128:
            raise ValueError('Password must have length between 8 and 128 chars')
        
        if not any(char in ascii_lowercase for char in password):
            raise ValueError('Password must contain a lower case letter')

        if not any(char in ascii_uppercase for char in password):
            raise ValueError('Password must contain a upper case letter')
        
        if not any(char in digits for char in password):
            raise ValueError('Password must contain a digits')

        if not any(char in ALLOWED_PUNCT for char in password):
            raise ValueError(
                "Password must contain one of the following special chars: "
                + "".join(sorted(ALLOWED_PUNCT))
            )

        # reject any char not in allowed set
        invalid = [char for char in password if char not in ALLOWED_CHARS]
        if invalid:
            raise ValueError(
                "Password contains invalid character(s): "
                + ", ".join(sorted(set(invalid)))
            )

        return cls(password)
    
    
    def get_hashed(self) -> str:
        """Return bcrypt hash (utf-8 string) of the secret password."""
        raw = self.get_secret_value().encode("utf-8")
        hashed = bcrypt.hashpw(raw, bcrypt.gensalt())
        return hashed.decode("utf-8")


    def __repr__(self):
        return f'PostCode({super().__repr__()})'
