import stripe
from ..config import settings

if settings.STRIPE_SECRET_KEY:
    stripe.api_key = settings.STRIPE_SECRET_KEY


def create_payment_intent(amount: int, payment_method_id: str) -> str:
    if not settings.STRIPE_SECRET_KEY:
        raise Exception("Stripe is not configured")
    
    payment_intent = stripe.PaymentIntent.create(
        amount=amount,
        currency="usd",
        payment_method=payment_method_id,
        confirm=True,
        automatic_payment_methods={
            'enabled': True,
            'allow_redirects': 'never'
        }
    )
    return payment_intent.id
