const data = name => cy.get(`[data-qa="${name}"]`)
const email = () => `webcom.qa.${Date.now()}.${Cypress._.random(100000, 999999)}@example.com`
const password = 'TesteWeb123'
function signup(address, name = 'Ana QA') {
  cy.visit('/login')
  data('signup-name').type(name)
  data('signup-email').type(address)
  data('signup-button').click()
}
function account(address) {
  signup(address)
  cy.contains('Enter Account Information', { matchCase: false }).should('be.visible')
  data('password').type(password)
  const fields = { first_name: 'Ana', last_name: 'QA', address: '10 Example Street',
    state: 'Ontario', city: 'Ottawa', zipcode: 'K1A0B1', mobile_number: '6135550100' }
  Object.entries(fields).forEach(([key, value]) => data(key).type(value))
  data('country').select('Canada')
  data('create-account').click()
  data('account-created').should('be.visible')
  data('continue-button').click()
}
function product(id = 1) {
  cy.visit(`/product_details/${id}`)
}
function add(count = 1) {
  cy.get('#quantity').clear().type(String(count))
  cy.contains('button', 'Add to cart').click()
  cy.get('#cartModal').should('be.visible').contains('View Cart').click()
}
function cartRow() {
  return cy.get('#cart_info_table tbody tr')
}
describe('WebCom', () => {
  let disposable
  afterEach(() => {
    if (!disposable) return
    const address = disposable
    disposable = undefined
    cy.request({ method: 'DELETE', url: '/api/deleteAccount', form: true,
      failOnStatusCode: false, body: { email: address, password } })
  })
  it('REG-01 cria conta e mostra o usuário autenticado', () => {
    disposable = email()
    account(disposable)
    cy.contains('Logged in as Ana QA').should('be.visible')
  })
  it('REG-02 rejeita e-mail já cadastrado', () => {
    disposable = email()
    account(disposable)
    cy.get('a[href="/logout"]').click()
    signup(disposable, 'Bruno QA')
    cy.contains('Email Address already exist!').should('be.visible')
    cy.get('[data-qa="create-account"]').should('not.exist')
  })
  it('PRO-01 encontra Blue Top pela pesquisa', () => {
    cy.visit('/products')
    cy.get('#search_product').type('Blue Top')
    cy.get('#submit_search').click()
    cy.contains('Searched Products', { matchCase: false }).should('be.visible')
    cy.contains('.productinfo p', 'Blue Top').should('be.visible')
  })
  it('PRO-02 exibe os detalhes do Blue Top', () => {
    cy.visit('/products')
    cy.get('a[href="/product_details/1"]').first().invoke('attr', 'href').then(href => cy.visit(href))
    cy.get('.product-information').within(() => {
      cy.contains('h2', 'Blue Top').should('be.visible')
      cy.contains('Rs. 500').should('be.visible')
      cy.contains('Category:').should('be.visible')
    })
  })
  it('CAR-01 coloca um Blue Top no carrinho', () => {
    product()
    add()
    cartRow().should('have.length', 1).and('contain.text', 'Blue Top').and('contain.text', 'Rs. 500')
    cartRow().find('.cart_quantity').should('contain.text', '1')
    cartRow().find('.cart_price').should('contain.text', 'Rs. 500')
    cartRow().find('.cart_total_price').should('contain.text', 'Rs. 500')
  })
  it('CAR-02 preserva quantidade e subtotal', () => {
    product()
    add(3)
    cartRow().should('have.length', 1).and('contain.text', 'Blue Top')
    cartRow().find('.cart_quantity').should('contain.text', '3')
    cartRow().find('.cart_total_price').should('contain.text', '1500')
  })
  it('CHK-01 conclui a compra com dados fictícios', () => {
    disposable = email()
    account(disposable)
    product()
    add()
    cartRow().should('contain.text', 'Blue Top')
    cy.contains('Proceed To Checkout').click()
    cy.get('#address_delivery').should('contain.text', '10 Example Street')
    cy.contains('Place Order').click()
    const fields = { 'name-on-card': 'Ana QA', 'card-number': '4111111111111111',
      cvc: '123', 'expiry-month': '12', 'expiry-year': '2030' }
    Object.entries(fields).forEach(([key, value]) => data(key).type(value))
    data('pay-button').click()
    data('order-placed').should('be.visible')
    cy.contains('Congratulations! Your order has been confirmed!').should('be.visible')
  })
  it('CHK-02 solicita autenticação de visitante', () => {
    product()
    add()
    cartRow().should('contain.text', 'Blue Top')
    cy.contains('Proceed To Checkout').click()
    cy.get('#checkoutModal').should('be.visible').within(() => {
      cy.contains('Register / Login').should('be.visible')
    })
    cy.location('pathname').should('eq', '/view_cart')
    data('pay-button').should('not.exist')
  })
})
