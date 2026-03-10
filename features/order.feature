Feature: Ecommerce Order

  Scenario: User places order successfully

    Given user is logged into the application
    When user adds products cheaper than 75 dollars
    And user increases quantity for items cheaper than 50 dollars
    And user completes checkout
    Then order should be placed successfully