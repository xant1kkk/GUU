from functools import reduce

# ИСХОДНЫЕ ДАННЫЕ
orders = (
    {"id": 1, "total": 1500, "status": "оплачен"},
    {"id": 2, "total": 2300, "status": "доставляется"},
    {"id": 3, "total": 900, "status": "новый"},
    {"id": 4, "total": 4500, "status": "оплачен"}
)


# УРОВЕНЬ 1. MAP
def get_total(order):
    return order["total"]


# УРОВЕНЬ 2. ФУНКТОР OPTIONALBOX
class OptionalBox:

    def init(self, value):
        self.value = value

    def map(self, function):
        return OptionalBox(
            function(self.value)
            if self.value is not None
            else None
        )


# УРОВЕНЬ 3. КАРРИРОВАНИЕ
def find_order(order_id):
    return lambda orders: reduce(
        lambda result, order:
            order if order["id"] == order_id else result,
        orders,
        None
    )


# УРОВЕНЬ 4. ЗАКОНЫ ФУНКТОРА
def identity(value):
    return value


def compose(first):
    return lambda second: lambda value: first(second(value))


def increment(value):
    return value + 1


def double(value):
    return value * 2


# ОТЛОЖЕННЫЕ ВЫЧИСЛЕНИЯ

totals_computation = lambda: map(get_total, orders)

order_computation = lambda: OptionalBox(find_order(2)(orders))

missing_computation = lambda: OptionalBox(find_order(10)(orders))

identity_computation = lambda: (
    OptionalBox(5).map(identity) == OptionalBox(5)
)

composition_computation = lambda: (
    OptionalBox(5).map(compose(double)(increment))
    == OptionalBox(5).map(increment).map(double)
)


# ИСПОЛНЕНИЕ ВЫЧИСЛЕНИЙ
print("УРОВЕНЬ 1. MAP")
print(reduce(
    lambda result, total: result + (total,),
    totals_computation(),
    ()
))


print("\nУРОВЕНЬ 2. OPTIONALBOX")
print(OptionalBox(100).map(increment))
print(OptionalBox(None).map(increment))


print("\nУРОВЕНЬ 3. КАРРИРОВАНИЕ")
print(order_computation())
print(missing_computation())


print("\nУРОВЕНЬ 4. ЗАКОНЫ ФУНКТОРА")
print("Закон тождества:", identity_computation())
print("Закон композиции:", composition_computation())