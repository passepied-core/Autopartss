Feature: Consulta de precios
  Scenario: El visitante ve el precio de un producto
    Given existe un producto llamado "Pastillas" con stock 10
    When consulto la lista de productos
    Then la respuesta es exitosa
    And la respuesta incluye "15000"
