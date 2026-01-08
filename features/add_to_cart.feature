Feature: Add product to cart
  As a user
  I want to add products to my cart from the products page
  So that I can purchase them later

  Scenario: Add product and verify cart and button
    Given I am on the products page
    When I add a product to the cart
    Then the product is added to the cart
    And the cart item count increases
    And the product button label changes to "Remove"
    When I remove the product from the cart
    Then the product is removed from the cart
    And the cart item count decreases
    And the product button label changes to "Add to cart"
