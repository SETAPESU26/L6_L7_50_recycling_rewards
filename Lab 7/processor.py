def parse_collection(text):
    if not isinstance(text, str):
        return None
    if ':' not in text:
        return None
    parts = text.split(':')
    if len(parts) != 2:
        return None
    material, kg_str = parts
    mat_clean = material.strip().title()
    if not mat_clean:
        return None
    try:
        kg = float(kg_str.strip())
        if kg < 0:
            return None
        return mat_clean, kg
    except (ValueError, TypeError):
        return None

def weight_average(weights_csv):
    if not isinstance(weights_csv, str):
        return 0
    parts = weights_csv.split(',')
    values = []
    for r in parts:
        cleaned = r.strip()
        if not cleaned:
            continue
        try:
            values.append(int(cleaned))
        except (ValueError, TypeError):
            continue
    if not values:
        return 0
    return sum(values) // len(values)

def net_points(text):
    if not isinstance(text, str):
        return 0.0
    if '|' not in text:
        return 0.0
    parts = text.split('|')
    if len(parts) != 2:
        return 0.0
    try:
        points = float(parts[0].strip())
        penalty = float(parts[1].strip())
        total = points * 2 - penalty
        return max(total, 0.0)
    except (ValueError, TypeError):
        return 0.0

def main():
    print("==== Running parse_collection ====")
    user_input = input("Enter material:weight in kg (e.g. paper:12): ")
    result = parse_collection(user_input)
    print("Material and Weight:", result)

    print("\n==== Running weight_average ====")
    user_input = input("Enter weights in kg as CSV (e.g. 5,12,20): ")
    result = weight_average(user_input)
    print("Average Weight:", result)

    print("\n==== Running net_points ====")
    user_input = input("Enter points|penalty (e.g. 80|10): ")
    result = net_points(user_input)
    print("Net Points:", result)

if __name__ == "__main__":
    main()
