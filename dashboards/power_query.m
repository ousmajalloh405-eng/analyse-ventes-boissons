// Préparation des données dans Power Query (version corrigée)
let
    Source = Excel.Workbook(File.Contents(DossierProjet & "\data\CocaCola_Ventas_Mundiales.xlsx"), null, true),
    Feuille = Source{[Item = "Sheet1", Kind = "Sheet"]}[Data],
    Entetes = Table.PromoteHeaders(Feuille, [PromoteAllScalars = true]),
    Types = Table.TransformColumnTypes(Entetes, {{"Pays", type text}, {"Produit", type text}, {"Année", Int64.Type}, {"Mois", Int64.Type}, {"Unités vendues", Int64.Type}, {"Prix unitaire (USD)", type number}, {"Coût unitaire (USD)", type number}, {"Canal de vente", type text}, {"URL IMG", type text}, {"URL PAYS", type text}, {"mois en lettre", type text}, {"url canaux", type text}}),
    PaysFr = [#"Alemania" = "Allemagne", #"Argentina" = "Argentine", #"Australia" = "Australie", #"Brasil" = "Brésil", #"Canadá" = "Canada", #"Chile" = "Chili", #"China" = "Chine", #"Colombia" = "Colombie", #"España" = "Espagne", #"Estados Unidos" = "États-Unis", #"Francia" = "France", #"India" = "Inde", #"Italia" = "Italie", #"Japón" = "Japon", #"México" = "Mexique", #"Nigeria" = "Nigeria", #"Perú" = "Pérou", #"Reino Unido" = "Royaume-Uni", #"Rusia" = "Russie", #"Sudáfrica" = "Afrique du Sud"],
    CanauxFr = [#"Distribuidor" = "Distributeur", #"Retail" = "Magasins", #"Restaurantes" = "Restaurants", #"Online" = "En ligne"],
    Traduit = Table.TransformColumns(Types, {{"Pays", each Record.FieldOrDefault(PaysFr, _, _), type text}, {"Canal de vente", each Record.FieldOrDefault(CanauxFr, _, _), type text}}),
    MoisAbrege = Table.AddColumn(Traduit, "Mois abrégé", each {"Jan", "Fév", "Mar", "Avr", "Mai", "Juin", "Juil", "Août", "Sept", "Oct", "Nov", "Déc"}{[Mois] - 1}, type text),
    Trimestre = Table.AddColumn(MoisAbrege, "Trimestre", each "T " & Text.From(Number.RoundUp([Mois] / 3)), type text),
    Index = Table.AddColumn(Trimestre, "Index trimestre", each [Année] * 4 + Number.RoundUp([Mois] / 3), Int64.Type),
    Ventes = Table.AddColumn(Index, "Montant de vente", each [Unités vendues] * [#"Prix unitaire (USD)"], type number),
    Couts = Table.AddColumn(Ventes, "Cout de vente", each [Unités vendues] * [#"Coût unitaire (USD)"], type number),
    Marges = Table.AddColumn(Couts, "Marge", each [Montant de vente] - [Cout de vente], type number)
in
    Marges
