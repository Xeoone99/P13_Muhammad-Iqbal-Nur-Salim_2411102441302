# main_app.py
import logging
from repositories import ProductRepository
# Import DebitCardPayment untuk Challenge DIP
from services import IPaymentProcessor, ShoppingCart, CashPayment, DebitCardPayment 
from models import Product # Diperlukan untuk type hint di _handle_add_item

LOGGER = logging.getLogger('MAIN_APP')

class PosApp:
    """Kelas Orchestrator (Aplikasi Utama). Hanya mengkoordinasi flow dan menerapkan DI."""

    def __init__(self, repository: ProductRepository, payment_processor: IPaymentProcessor):
        self.repository = repository
        self.payment_processor = payment_processor
        self.cart = ShoppingCart()
        LOGGER.info("POS Application Initialized.")

    def _display_menu(self):
        LOGGER.info("\n--- DAFTAR PRODUK ---")
        for p in self.repository.get_all():
            LOGGER.info(f"[{p.id}] {p.name} - Rp{p.price:,.0f}")

    def _handle_add_item(self):
        product_id = input("Masukkan ID Produk: ").strip().upper()
        product = self.repository.get_by_id(product_id)

        if not product:
            LOGGER.warning("Produk tidak ditemukan.")
            return

        try:
            quantity = input(f"Jumlah (default 1): ")
            if not quantity:
                quantity = 1
            else:
                quantity = int(quantity)

            if quantity <= 0:
                raise ValueError
            
            self.cart.add_item(product, quantity)
        except ValueError:
            LOGGER.error("Jumlah tidak valid. Harap masukkan angka positif.")

    def _handle_checkout(self):
        total = self.cart.total_price
        if total == 0:
            LOGGER.warning("Keranjang kosong.")
            return

        LOGGER.info(f"\n--- Total Belanja: Rp{total:,.0f} ---")
        
        # Proses pembayaran menggunakan DEPENDENCY INJECTED PROCESSOR
        success = self.payment_processor.process(total) 

        if success:
            LOGGER.info("TRANSAKSI BERHASIL.")
            self._print_receipt()
            self.cart = ShoppingCart() # Reset cart
        else:
            LOGGER.error("TRANSAKSI GAGAL.")

    def _print_receipt(self):
        LOGGER.info("\n--- STRUK PEMBELIAN ---")
        for item in self.cart.get_items():
            LOGGER.info(f"[{item.product.id}] {item.product.name} ({item.quantity}x) = Rp{item.subtotal:,.0f}")
        LOGGER.info("-----------------------------")
        LOGGER.info(f"TOTAL AKHIR: Rp{self.cart.total_price:,.0f}")
        LOGGER.info("-----------------------------\n")

if __name__ == "__main__":
    # --- TITIK MASUK UTAMA (Orchestration) ---

    # Setup logging awal
    logging.basicConfig(level=logging.INFO, format='%(name)s - %(levelname)s - %(message)s')

    # 1. Instantiate Data
    repo = ProductRepository()

    # 2. Instantiate Service (Implementasi Konkret)
    # TANTANGAN DIP/OCP: Menggunakan DebitCardPayment()
    payment_method = DebitCardPayment() 

    # 3. Inject Dependencies ke Aplikasi Utama
    app = PosApp(repository=repo, payment_processor=payment_method)

    # Tambahkan loop CLI sederhana untuk interaksi
    while True:
        print("\n=== MENU ===")
        print("1. Tampilkan Produk")
        print("2. Tambah ke keranjang")
        print("3. Checkout")
        print("4. Keluar")
        choice = input("Pilih opsi (1-4): ")

        if choice == "1":
            app._display_menu()
        elif choice == "2":
            app._handle_add_item()
        elif choice == "3":
            app._handle_checkout()
        elif choice == "4":
            LOGGER.info("Aplikasi dihentikan.")
            break
        else:
            LOGGER.warning("Pilihan tidak valid.")