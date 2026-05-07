import re

with open("booktoscarp.html", "r", encoding="utf-8") as f:
    html = f.read()

image_pattern = r'<img\s+src="([^"]+).+">'
price_pattern = r'<p class="price_color">£([0-9]+\.[0-9]+)</p>'
product_pattern = r'<a\shref="([^"]+.+)"><img\s+src="[^"]+.+">'
images = re.findall(image_pattern, html)
prices = re.findall(price_pattern, html)
products = re.findall(product_pattern, html)

print(len(images))
print(len(prices))
print(len(products))

for img, price, product in zip(images, prices, products):
    print(f"Image: {img}")
    print(f"Price: £{price}")
    print(f"Product: {product}")
    