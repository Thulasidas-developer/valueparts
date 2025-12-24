from mycarapp.models import Product

class Cart():
    def __init__(self, request):
        self.session = request.session
        
        cart = self.session.get('cart')   # <-- USE SINGLE NAME
        
        if not cart:
            cart = self.session['cart'] = {}
        
        self.cart = cart


    def add(self, product, quantity):
        product_id = str(product.id)

        if product_id in self.cart:
            # increment qty
            self.cart[product_id] += int(quantity)
        else:
            # create new cart item
            self.cart[product_id] = int(quantity)

        self.session.modified = True


    def __len__(self):
        """
        Total items count in cart
        """
        return sum(self.cart.values())


    def get_prods(self):
        """
        Returns product objects from DB
        """
        product_ids = self.cart.keys()
        return Product.objects.filter(id__in=product_ids)


    def get_quants(self):
        """
        Returns item quantities
        """
        return self.cart
    
    def update(self, product, quantity):
        product_id = str(product)
        product_qty = int(quantity)
        self.cart[product_id] = product_qty
        self.session.modified = True
        return self.cart

    def delete(self, product):
        product_id = str(product)
        if product_id in self.cart:
            del self.cart[product_id]
        self.session.modified = True
