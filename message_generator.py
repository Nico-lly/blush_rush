def generate_message(
    product_name: str,
    price: float,
    old_price: float | None,
    discount: float | None,
    link: str,
) -> str:
    """
    Gera uma mensagem de oferta para envio no Telegram.
    """

    message = f" <b>{product_name}</b> \n\n"

    if old_price is not None:
        message += f"💔 De <s>R$ {old_price:.2f}</s> \n💖 Por <b>R$ {price:.2f}</b>\n"
    else:
        message += f"💖 <b>R$ {price:.2f}</b>\n"

    if discount is not None:
        message += f"✨ <b>{discount:.0f}% OFF!!!</b>\n"

    message += f"🛍️ ADICIONA A NECESSAIRE: <a href=\"{link}\">COMPRAR AGORA</a>"

    return message