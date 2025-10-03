import { create } from 'zustand';
import { cartAPI } from '../services/api';

const useCartStore = create((set) => ({
  cart: null,
  isLoading: false,

  fetchCart: async () => {
    set({ isLoading: true });
    try {
      const response = await cartAPI.get();
      set({ cart: response.data, isLoading: false });
    } catch (error) {
      set({ isLoading: false });
    }
  },

  addToCart: async (productId, quantity = 1) => {
    try {
      const response = await cartAPI.addItem({ product_id: productId, quantity });
      set({ cart: response.data });
      return true;
    } catch (error) {
      console.error('Failed to add to cart:', error);
      return false;
    }
  },

  updateQuantity: async (itemId, quantity) => {
    try {
      const response = await cartAPI.updateItem(itemId, { quantity });
      set({ cart: response.data });
    } catch (error) {
      console.error('Failed to update cart:', error);
    }
  },

  removeItem: async (itemId) => {
    try {
      const response = await cartAPI.removeItem(itemId);
      set({ cart: response.data });
    } catch (error) {
      console.error('Failed to remove item:', error);
    }
  },

  clearCart: async () => {
    try {
      await cartAPI.clear();
      set({ cart: null });
    } catch (error) {
      console.error('Failed to clear cart:', error);
    }
  },

  getTotal: () => {
    const state = useCartStore.getState();
    if (!state.cart?.items) return 0;
    return state.cart.items.reduce(
      (total, item) => total + item.product.price * item.quantity,
      0
    );
  },
}));

export default useCartStore;
