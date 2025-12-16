# services.py
from abc import ABC, abstractmethod
import logging
from models import Product, CartItem # Wajib diimpor dari models.py
from typing import List

LOGGER = logging.getLogger('SERVICES')

# --- INTERFACE PEMBAYARAN (Diperlukan untuk DIP/OCP) ---
class IPaymentProcessor(ABC):
    @abstractmethod
    def process(self, amount: float) -> bool:
        pass

# --- IMPLEMENTASI PEMBAYARAN TUNAI ---
class CashPayment(IPaymentProcessor):
    def process(self, amount: float) -> bool:
        LOGGER.info(f"Menerima TUNAI sejumlah: Rp{amount:,.0f}")
        return True

# --- IMPLEMENTASI PEMBAYARAN KARTU DEBIT (CHALLENGE OCP/DIP) ---
class DebitCardPayment(IPaymentProcessor):
    """Implementasi Pembayaran Menggunakan Kartu Debit."""
    def process(self, amount: float) -> bool:
        LOGGER.info(f"Memproses pembayaran Kartu Debit sejumlah: Rp{amount:,.0f}")
        
        # Simulasi logika otorisasi kartu debit
        if amount > 100000000: 
             LOGGER.error("Pembayaran Kartu Debit GAGAL: Melebihi batas transaksi.")
             return False
        
        LOGGER.info("Pembayaran Kartu Debit BERHASIL.")
        return True

# --- SERVICE KERANJANG BELANJA (Logika Inti Bisnis) ---
class ShoppingCart:
    """Mengelola item, kuantitas, dan total harga pesanan (SRP)."""
    
    def __init__(self):
        self.items: dict[str, CartItem] = {}

    def add_item(self, product: Product, quantity: int = 1):
        if product.id in self.items:
            self.items[product.id].quantity += quantity
        else:
            self.items[product.id] = CartItem(product=product, quantity=quantity)
        LOGGER.info(f"Added {product.name} x {quantity} to cart.")

    def get_items(self) -> List[CartItem]:
        return list(self.items.values())

    @property
    def total_price(self) -> float:
        return sum(item.subtotal for item in self.items.values())