Feature: Login functionality
  As a valid user
  I want to login to the application
  So that I can see the products listed on the home page

  Scenario: Verify that a valid user is able to login and see the home page where the products are listed
    Given the user is on the login page
    When the user logs in with username "standard_user" and password "secret_sauce"
    Then the user should see the home page with products listed
