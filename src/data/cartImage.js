// 合作明細（購物車）裡的商品圖片
import placeholder from '@/assets/img/placeholder-cart.svg'

export const CART_DEFAULT_IMG = placeholder

// 目前先統一顯示預設圖片。
// 之後想改回顯示各合作提案自己的照片，把這裡改成 true 即可；
// 若照片讀取失敗，仍會自動換回預設圖片。
export const USE_PRODUCT_IMAGE = false

export function cartItemImg(item) {
    return USE_PRODUCT_IMAGE && item && item.img ? item.img : CART_DEFAULT_IMG
}

export function onCartImgError(e) {
    if (e.target.src !== CART_DEFAULT_IMG) e.target.src = CART_DEFAULT_IMG
}
