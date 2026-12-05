Feature: Acceso de usuarios
  Scenario: El visitante puede abrir la pagina de inicio de sesion
    Given soy un visitante
    When abro la pagina de inicio de sesion
    Then la respuesta es exitosa
