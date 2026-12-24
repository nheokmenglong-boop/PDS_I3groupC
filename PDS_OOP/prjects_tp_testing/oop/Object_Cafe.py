from shop_acc import ShopWallet

b1 = ShopWallet("Toul Kork", 150)
b1.record_transaction(45.50)
b1.record_transaction(-20)
b1.record_transaction(32.25)
b1.summary()

b2 = ShopWallet("BKK1", 200)
b2.record_transaction(60)
b2.record_transaction(-8.50)
b2.summary()