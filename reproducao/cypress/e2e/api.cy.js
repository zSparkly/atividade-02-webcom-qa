function json(body) {
  return typeof body === 'string' ? JSON.parse(body) : body
}
describe('API pública de catálogo', () => {
  it('API-01 lista produtos com identidade, nome e preço', () => {
    cy.request('/api/productsList').then(({ status, body }) => {
      expect(status).to.eq(200)
      const payload = json(body)
      expect(payload.responseCode).to.eq(200)
      expect(payload.products).to.be.an('array').and.not.be.empty
      expect(payload.products[0]).to.include.keys('id', 'name', 'price')
    })
  })
  it('API-02 pesquisa sem termo devolve erro de validação', () => {
    cy.request({ method: 'POST', url: '/api/searchProduct', form: true,
      body: {}, failOnStatusCode: false }).then(({ status, body }) => {
      expect([200, 400]).to.include(status)
      const payload = json(body)
      expect(payload.responseCode).to.eq(400)
      expect(payload.message).to.include('search_product')
    })
  })
})
