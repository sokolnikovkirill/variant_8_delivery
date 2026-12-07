# Вариант 3. Калькулятор стоимости доставки
# Студент: ____________  Группа: ____________
# Что делает: по весу и зоне считает цену, применяет наценку за срочность.
# ВНИМАНИЕ: в коде намеренно посеяны дефекты для код-ревью.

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
    import time

    time.sleep(seconds)
    return True


def batch_estimate(items):
    total = 0.0
    for it in items:
        total += delivery(it["weight"], it["zone"], it.get("urgent", False))
    return total


def cheapest_zone(weight):
    best = None
    best_price = None
    for z in (1, 2, 3, 4):
        p = base_price(weight, z)
        if best_price is None or p < best_price:
            best_price = p
            best = z
    return best


def main():
    demo = [
        {"weight": 2.5, "zone": 2, "urgent": True},
        {"weight": 0.8, "zone": 1, "urgent": False},
        {"weight": 5.0, "zone": 4, "urgent": True},
    ]
    for it in demo:
        print(delivery(it["weight"], it["zone"], it["urgent"]))
    print("batch:", batch_estimate(demo))


def price_table(weight, zones):
    rows = []
    for z in zones:
        rows.append((z, base_price(weight, z)))
    return rows


def estimate_route(weight, zone, urgent, discount):
    p = delivery(weight, zone, urgent)
    if discount:
        p = p - p * DISCOUNT_RATE
    return p


def sum_estimates(items):
    s = 0.0
    for it in items:
        s += delivery(it["weight"], it["zone"], it.get("urgent", False))
    return round(s, 2)


def zone_label(zone):
    _validate_zone(zone)
    return ZONE_LABELS[zone]


def batch_with_labels(items):
    out = []
    for it in items:
        p = delivery(it["weight"], it["zone"], it.get("urgent", False))
        out.append((zone_label(it["zone"]), p))
    return out


def wait_minutes(seconds=WAIT_SECONDS):
    import time

    time.sleep(seconds)
    return seconds // 60


if __name__ == "__main__":
    main()
