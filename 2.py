import struct
import math


def read_bmp_header(f):
    header = f.read(54)
    width = struct.unpack('<I', header[18:22])[0]
    height = struct.unpack('<I', header[22:26])[0]
    return header, width, height


def coeff(x, y, xmax, ymax):
    xc = xmax / 2
    yc = 3 * ymax / 8

    r1 = 4 * ymax / 15
    r2 = r1 + ymax / 12

    d = math.sqrt((x - xc) ** 2 + (y - yc) ** 2)

    if d <= r1:
        return 0
    if d >= r2:
        return 1

    a = (d - r1) / (r2 - r1)
    return 3 * a * a - 2 * a * a * a


def blend_images(file1, file2, output):
    with open(file1, 'rb') as f, open(file2, 'rb') as g, open(output, 'wb') as h:
        header1, xmax, ymax = read_bmp_header(f)
        header2, xmax2, ymax2 = read_bmp_header(g)

        if xmax != xmax2 or ymax != ymax2:
            raise ValueError("Зображення мають різні розміри!")

        h.write(header1)

        padding = xmax % 4

        for y in range(ymax):
            for x in range(xmax):
                bgr1 = f.read(3)
                bgr2 = g.read(3)

                m = coeff(x, y, xmax, ymax)

                new_pixel = bytes([
                    round(bgr1[0] * m + bgr2[0] * (1 - m)),
                    round(bgr1[1] * m + bgr2[1] * (1 - m)),
                    round(bgr1[2] * m + bgr2[2] * (1 - m)),
                ])

                h.write(new_pixel)

            if padding:
                f_pad = f.read(padding)
                g_pad = g.read(padding)
                h.write(f_pad)


if __name__ == "__main__":
    blend_images("photo1.bmp", "photo2.bmp", "result.bmp")
