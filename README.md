# -spis=["Заказ №45812 оформлен, трек-код: TRK#998@1_xZ",
"Привет, как дела? Вчера видел пр!вет_м*р на главной странице.",
"Ошибка авторизации пользователя u$er_name%2026 при входе в систему.",
"Скидка 50% по промокоду S@LE_2026!# действует до конца недели.",
"Лог сервера: [ERROR] invalid token &^%$#@_null_ptr в модуле оплаты.",
"Настоящийтекст без пробелов но с вкраплением абракад@бра*123 внутри.",
"Файл сохранен по пути C:\Temp\doc_v1[draft]~1.tmp успешно.",
"Комментарий спам-бота: «Купите наш товар с&йт.рф/$$$ прямо сейчас!»"
]
clean_msg = lambda msg: " ".join(
    word
    for msg in spis
        for word in msg.split()
                if word.isalpha()
)
result = []
for message in spis:
    cleaned = clean_msg(message)
    result.append(cleaned)
print(result)
