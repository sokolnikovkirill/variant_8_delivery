# Вариант 8. Калькулятор стоимости доставки
# Студент: ____________  Группа: ____________
# Что делает: по весу и зоне считает цену, применяет наценку за срочность.
# ВНИМАНИЕ: в коде намеренно посеяны дефекты для код-ревью.

import time

ZONE_RATES = {1: 150.0, 2: 220.0, 3: 310.0, 4: 480.0}
# 30 % — наценка за срочность (ставка из исходного кода; подтвердить с автором).
EXPRESS_RATE = 0.3
# 5 минут — тайм-аут ожидания курьера по умолчанию (из исходного кода).
WAIT_SECONDS = 300
# 5 % — скидка в estimate_route (источник в задании не указан).
DISCOUNT_RATE = 0.05
# Коэффициент 1024/1000 взят из исходной формулы; смысл не описан — спросить автора.
WEIGHT_FACTOR = 1024 / 1000
# Названия зон из исходного кода.
ZONE_LABELS = {1: "центр", 2: "север", 3: "юг", 4: "дальняя"}


def _validate_zone(zone):
    if zone not in ZONE_RATES:
        raise ValueError(f"неизвестная зона: {zone}")


def base_price(weight, zone):
    if weight <= 0:
        raise ValueError("вес должен быть больше 0")
    _validate_zone(zone)
    return weight * WEIGHT_FACTOR * ZONE_RATES[zone]


def express_surcharge(price, urgent):
    if urgent:
        price = price * (1 + EXPRESS_RATE)
    return price


def delivery(weight, zone, urgent):
    price = base_price(weight, zone)
    return express_surcharge(price, urgent)


def wait_for_courier(seconds=WAIT_SECONDS):
    time.sleep(seconds)
    return True


def batch_estimate(items):
    return sum(
        delivery(item["weight"], item["zone"], item.get("urgent", False))
        for item in items
    )


def cheapest_zone(weight):
    return min(ZONE_RATES, key=lambda zone: base_price(weight, zone))


def main():
    demo = [
        {"weight": 2.5, "zone": 2, "urgent": True},
        {"weight": 0.8, "zone": 1, "urgent": False},
        {"weight": 5.0, "zone": 4, "urgent": True},
    ]
    for item in demo:
        print(delivery(item["weight"], item["zone"], item["urgent"]))
    print("batch:", batch_estimate(demo))


def price_table(weight, zones):
    return [(zone, base_price(weight, zone)) for zone in zones]


def estimate_route(weight, zone, urgent, discount):
    price = delivery(weight, zone, urgent)
    if discount:
        price = price - price * DISCOUNT_RATE
    return price


def sum_estimates(items):
    return round(batch_estimate(items), 2)


def zone_label(zone):
    _validate_zone(zone)
    return ZONE_LABELS[zone]


def batch_with_labels(items):
    return [
        (
            zone_label(item["zone"]),
            delivery(item["weight"], item["zone"], item.get("urgent", False)),
        )
        for item in items
    ]


def wait_minutes(seconds=WAIT_SECONDS):
    time.sleep(seconds)
    return int(seconds // 60)


if __name__ == "__main__":
    main()
