const API_URL = 'http://localhost:8000';

async function loadProducts() {
    try {
        const response = await fetch(`${API_URL}/products/all`);
        const products = await response.json();
        
        displayProducts(products);
    } catch (error) {
        console.error('Ошибка загрузки товаров:', error);
        document.getElementById('productsGrid').innerHTML = 
            '<div class="loading">Ошибка загрузки товаров. Проверьте подключение к серверу.</div>';
    }
}

function displayProducts(products) {
    const grid = document.getElementById('productsGrid');
    
    if (products.length === 0) {
        grid.innerHTML = '<div class="loading">Товары не найдены</div>';
        return;
    }
    
    console.log('Products:', products); // Отладка
    
    grid.innerHTML = products.map((product, index) => {
        const imgUrl = `/${product.image_path}`;
        console.log('Image URL:', imgUrl); // Отладка
        return `
        <div class="product-card" onclick="showProductDetails(${product.id})" style="animation-delay: ${index * 0.1}s">
            <img src="${imgUrl}" alt="${product.name}" class="product-image" 
                 onerror="this.src='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22400%22 height=%22300%22%3E%3Crect fill=%22%231A1A1A%22 width=%22400%22 height=%22300%22/%3E%3Ctext fill=%22%23666%22 x=%2250%25%22 y=%2250%25%22 text-anchor=%22middle%22 dy=%22.3em%22%3EИзображение%3C/text%3E%3C/svg%3E'">
            <div class="product-info">
                <span class="product-category">${product.category.name}</span>
                <h3 class="product-name">${product.name}</h3>
                <p class="product-description">${product.description || 'Описание отсутствует'}</p>
                <div class="product-price">${formatPrice(product.price)}</div>
            </div>
        </div>
    `;
    }).join('');
}

async function showProductDetails(productId) {
    try {
        const response = await fetch(`${API_URL}/products/get/${productId}`);
        const product = await response.json();
        
        const modalBody = document.getElementById('modalBody');
        modalBody.innerHTML = `
            <img src="/${product.image_path}" alt="${product.name}" class="modal-image"
                 onerror="this.src='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22800%22 height=%22400%22%3E%3Crect fill=%22%231A1A1A%22 width=%22800%22 height=%22400%22/%3E%3Ctext fill=%22%23666%22 x=%2250%25%22 y=%2250%25%22 text-anchor=%22middle%22 dy=%22.3em%22%3EИзображение%3C/text%3E%3C/svg%3E'">
            <div class="modal-info">
                <span class="modal-category">${product.category.name}</span>
                <h2 class="modal-name">${product.name}</h2>
                <p class="modal-description">${product.description || 'Описание отсутствует'}</p>
                <div class="modal-price">${formatPrice(product.price)}</div>
            </div>
        `;
        
        document.getElementById('productModal').classList.add('active');
        document.body.style.overflow = 'hidden';
    } catch (error) {
        console.error('Ошибка загрузки деталей товара:', error);
    }
}

function closeModal() {
    document.getElementById('productModal').classList.remove('active');
    document.body.style.overflow = 'auto';
}

function formatPrice(price) {
    return new Intl.NumberFormat('ru-RU', {
        style: 'currency',
        currency: 'RUB',
        minimumFractionDigits: 0,
        maximumFractionDigits: 2
    }).format(price);
}

// Закрытие модального окна по Escape
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
        closeModal();
    }
});

// Загрузка товаров при загрузке страницы
document.addEventListener('DOMContentLoaded', loadProducts);
