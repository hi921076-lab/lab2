MAX_BAGGAGE_WEIGHT = 50.0
EXCESS_RATE_PER_KG = 15.0
ADDITIONAL_BAG_FEE = 50.0
LOYALTY_DISCOUNT_RATE = 0.15
def get_baggage_allowance(ticket_class: str) -> float:
    allowances = {
        "economy": 23.0,
        "business": 32.0,
        "first": 40.0,
    }
    return allowances.get(ticket_class.strip().lower(), 0.0)
def calculate_excess_fee(weight: float, allowance: float) -> float:
    if weight <= allowance:
        return 0.0
    excess_kg = weight - allowance
    return excess_kg * EXCESS_RATE_PER_KG
def calculate_discount(total: float, membership: bool) -> float:
    if membership:
        return total * (1.0 - LOYALTY_DISCOUNT_RATE)
    return total
def display_receipt(
    passenger_name: str,
    destination: str,
    ticket_class: str,
    allowance: float,
    main_weight: float,
    extra_bags: int,
    excess_fee: float,
    extra_bag_fee: float,
    subtotal: float,
    is_member: bool,
    final_total: float,
) -> None:
    discount_amount = subtotal - final_total
    print("\n" + "=" * 44)
    print("AIRLINE RECEIPT")
    print("=" * 44)
    print(f"Passenger:       {passenger_name}")
    print(f"Destination:     {destination}")
    print(f"Ticket Class:    {ticket_class.title()}")
    print(f"Allowance:       {allowance:.1f} kg")
    print(f"Main Bag Weight: {main_weight:.1f} kg")
    print(f"Extra Bags:      {extra_bags}")
    print("-" * 44)
    print(f"Excess Weight Fee: ${excess_fee:.2f}")
    print(f"Additional Bags:   ${extra_bag_fee:.2f}")
    print(f"Subtotal:          ${subtotal:.2f}")
    if is_member:
        print(f"Loyalty (15%):    -${discount_amount:.2f}")
    else:
        print("Loyalty (15%):     $0.00 (Non-member)")
    print("-" * 44)
    print(f"TOTAL DUE:         ${final_total:.2f}")
    print("=" * 44 + "\n")
def prompt_non_negative_float(prompt_text: str) -> float:
    while True:
        raw = input(prompt_text).strip()
        try:
            value = float(raw)
            if value < 0:
                print("Negative numbers are not allowed. Try again.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number. Try again.")
def prompt_non_negative_int(prompt_text: str) -> int:
    while True:
        raw = input(prompt_text).strip()
        try:
            value = int(raw)
            if value < 0:
                print("Negative numbers are not allowed. Try again.")
                continue
            return value
        except ValueError:
            print("Invalid input: please enter a whole number (0 or more). Try again.")
def prompt_yes_no(prompt_text: str) -> bool:
    while True:
        answer = input(prompt_text).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("please enter 'y' or 'n'.")
def main() -> None:
    print("international Airline Baggage Fee Calculator")
    print(f"Note: Main bags over {MAX_BAGGAGE_WEIGHT:.0f} kg are rejected.\n")
    while True:
        passenger_name = input("passenger name: ").strip() or "Passenger"
        destination = input("destination: ").strip() or "International"
        ticket_class = input(
            "Ticket class (Economy, Business, First or Other): "
        ).strip()
        main_weight = prompt_non_negative_float("Main baggage weight (kg): ")
        if main_weight > MAX_BAGGAGE_WEIGHT:
            print(
                f"\nREJECTED: Main baggage weighs {main_weight:.1f} kg, which exceeds "
                f"the maximum allowed weight of {MAX_BAGGAGE_WEIGHT:.0f} kg. "
                "No baggage fees calculated.\n"
            )
        else:
            extra_bags = prompt_non_negative_int("number of additional bags: ")
            is_member = prompt_yes_no("loyalty program member? (y/n): ")
            allowance = get_baggage_allowance(ticket_class)
            excess_fee = calculate_excess_fee(main_weight, allowance)
            extra_bag_fee = extra_bags * ADDITIONAL_BAG_FEE
            subtotal = excess_fee + extra_bag_fee
            final_total = calculate_discount(subtotal, is_member)
            display_receipt(
                passenger_name=passenger_name,
                destination=destination,
                ticket_class=ticket_class,
                allowance=allowance,
                main_weight=main_weight,
                extra_bags=extra_bags,
                excess_fee=excess_fee,
                extra_bag_fee=extra_bag_fee,
                subtotal=subtotal,
                is_member=is_member,
                final_total=final_total,
            )
        if not prompt_yes_no(" another passenger? (y/n): "):
            print("Have a safe flight!")
            break
if __name__ == "__main__":
    main()