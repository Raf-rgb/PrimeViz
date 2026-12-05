from utils.formulas import first_n_primes, get_coors

def display_canvas():
    primes = first_n_primes(2000)
    p_max  = max(primes)

    w = 100
    h = int(w / 2)

    center_x = (w - 1) /2
    center_y = (h - 1) / 2

    scale_x = center_x / p_max
    scale_y = center_y / p_max

    canvas = [" "] * (w * h)

    for p in primes:
        x, y = get_coors(p)

        x = round(center_x + x * scale_x)
        y = round(center_y - y * scale_y)

        index = x + y * w

        canvas[index] = "."

    for i in range(0, len(canvas), w):
        print("".join(canvas[i:i+w]))

if __name__ == "__main__":
    display_canvas()