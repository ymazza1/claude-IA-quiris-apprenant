namespace Commandes;

/// <summary>Frais de livraison d'une commande, selon le canal, la zone du client et le poids total.</summary>
public static class FraisLivraison
{
    // TODO étape 2 : extraire ici le calcul des frais de port de CalculateurCommande.Calculer
    // (bloc « frais de port »), puis faire appeler cette méthode par CalculateurCommande.
    public static decimal Calculer(string canal, int zone, decimal poidsKg, decimal totalHT, bool livraisonDomicile) =>
        throw new NotImplementedException("TODO étape 2 : extraire le calcul des frais de livraison");
}
