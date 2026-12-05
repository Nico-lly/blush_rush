from message_generator import generate_message
from telegram_bot import send_message


message = generate_message(
    product_name="Hidratante Facial",
    price=59.90,
    old_price=89.90,
    discount=33,
    link="https://exemplo.com/produto",
)

print(message)

response = send_message(message)

print(response)