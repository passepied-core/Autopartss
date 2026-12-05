Feature: Catalogo de productos
  Scenario: El producto aparece en la API de productos
    Given existe un producto llamado "Pastillas" con stock 10
    When consulto la lista de productos
    Then la respuesta es exitosa
    And la respuesta incluye "Pastillas"
