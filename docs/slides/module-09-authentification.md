# Module 9 : Authentification et Autorisation

## Workshop TaskFlow - Blazor .NET 8

---

## Objectifs du Module

- Distinguer authentification et autorisation
- Comprendre les JSON Web Tokens (JWT)
- Configurer l'authentification JWT dans ASP.NET Core
- Creer des pages Login et Register dans Blazor
- Proteger les routes et les endpoints API
- Implementer un AuthenticationStateProvider
- Appliquer les bonnes pratiques de securite

---

## Authentification vs Autorisation

| Authentification | Autorisation |
|-----------------|-------------|
| **Qui etes-vous ?** | **Que pouvez-vous faire ?** |
| Verifier l'identite | Verifier les permissions |
| Login / mot de passe | Roles / policies |
| Se produit en premier | Se produit apres |
| HTTP 401 Unauthorized | HTTP 403 Forbidden |

```
Utilisateur → [Authentification] → [Autorisation] → Ressource
              "Je suis Alice"      "Alice peut-elle   "Acces
                                    voir cette page?"   accorde"
```

---

## Les methodes d'authentification

| Methode | Usage |
|---------|-------|
| **Cookies** | Applications web traditionnelles |
| **JWT** | APIs, SPAs, mobile |
| **OAuth 2.0** | Connexion via Google, GitHub... |
| **API Keys** | APIs simples, machine-to-machine |

Pour notre API + Blazor, nous utilisons **JWT**.

---

## Qu'est-ce qu'un JWT ?

> **JWT** = JSON Web Token

Un jeton **autosuffisant** qui contient les informations de l'utilisateur.

```
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.
eyJzdWIiOiIxIiwibmFtZSI6IkFsaWNlIiwicm9sZSI6IkFkbWluIn0.
SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c
```

Trois parties separees par des points :
1. **Header** (en-tete)
2. **Payload** (contenu)
3. **Signature** (verification)

---

## Structure du JWT : Header

```json
{
  "alg": "HS256",    // Algorithme de signature
  "typ": "JWT"       // Type de token
}
```

Encode en **Base64Url** :
```
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9
```

Algorithmes courants :
- **HS256** : cle symetrique (secret partage)
- **RS256** : cle asymetrique (paire publique/privee)

---

## Structure du JWT : Payload

```json
{
  "sub": "1",                     // Subject (ID utilisateur)
  "name": "Alice Dupont",         // Nom
  "email": "alice@example.com",   // Email
  "role": "Admin",                // Role
  "iat": 1704067200,              // Issued At (date creation)
  "exp": 1704153600               // Expiration
}
```

Le payload contient des **claims** (revendications).

**Attention :** le payload est encode, pas chiffre ! Ne jamais y mettre de secrets.

---

## Structure du JWT : Signature

```
HMACSHA256(
  base64UrlEncode(header) + "." +
  base64UrlEncode(payload),
  secret
)
```

La signature garantit que le token n'a **pas ete modifie**.

```
┌──────────┐    ┌──────────┐    ┌──────────┐
│  Header  │ .  │ Payload  │ .  │Signature │
│ (base64) │    │ (base64) │    │ (HMAC)   │
└──────────┘    └──────────┘    └──────────┘
      │               │               │
      └───────────────┴───── verifie ──┘
```

---

## Les Claims

Les **claims** sont des paires cle/valeur dans le token :

```csharp
var claims = new List<Claim>
{
    new Claim(ClaimTypes.NameIdentifier, utilisateur.Id.ToString()),
    new Claim(ClaimTypes.Name, utilisateur.Nom),
    new Claim(ClaimTypes.Email, utilisateur.Email),
    new Claim(ClaimTypes.Role, utilisateur.Role),
    // Claims personnalises
    new Claim("departement", "Informatique"),
    new Claim("niveau", "Senior")
};
```

Claims standards :
- `sub` : identifiant unique
- `name` : nom affichable
- `role` : role de l'utilisateur
- `exp` : date d'expiration

---

## Modeles utilisateur

```csharp
// Models/Utilisateur.cs
public class Utilisateur
{
    public int Id { get; set; }
    public string Nom { get; set; } = string.Empty;
    public string Email { get; set; } = string.Empty;
    public string MotDePasseHash { get; set; } = string.Empty;
    public string Role { get; set; } = "Utilisateur";
}

// Models/LoginRequest.cs
public class LoginRequest
{
    [Required] public string Email { get; set; } = string.Empty;
    [Required] public string MotDePasse { get; set; } = string.Empty;
}

// Models/RegisterRequest.cs
public class RegisterRequest
{
    [Required] public string Nom { get; set; } = string.Empty;
    [Required][EmailAddress] public string Email { get; set; } = string.Empty;
    [Required][MinLength(6)] public string MotDePasse { get; set; } = string.Empty;
}
```

---

## Generation du token

```csharp
// Services/TokenService.cs
public class TokenService : ITokenService
{
    private readonly IConfiguration _config;

    public TokenService(IConfiguration config)
    {
        _config = config;
    }

    public string GenererToken(Utilisateur utilisateur)
    {
        var claims = new List<Claim>
        {
            new(ClaimTypes.NameIdentifier, utilisateur.Id.ToString()),
            new(ClaimTypes.Name, utilisateur.Nom),
            new(ClaimTypes.Email, utilisateur.Email),
            new(ClaimTypes.Role, utilisateur.Role)
        };

        var key = new SymmetricSecurityKey(
            Encoding.UTF8.GetBytes(_config["Jwt:Secret"]!));
        var creds = new SigningCredentials(key, SecurityAlgorithms.HmacSha256);

        var token = new JwtSecurityToken(
            issuer: _config["Jwt:Issuer"],
            audience: _config["Jwt:Audience"],
            claims: claims,
            expires: DateTime.UtcNow.AddHours(24),
            signingCredentials: creds);

        return new JwtSecurityTokenHandler().WriteToken(token);
    }
}
```

---

## Configuration JWT dans appsettings.json

```json
{
  "Jwt": {
    "Secret": "VotreCleSecreteTresLongueEtComplexeIci123456!",
    "Issuer": "TaskFlowApi",
    "Audience": "TaskFlowClient",
    "ExpirationHeures": 24
  }
}
```

**Important :** En production, la cle secrete doit etre stockee dans :
- Variables d'environnement
- Azure Key Vault
- User Secrets (.NET)

**Jamais** dans le code source !

---

## Configuration JWT dans Program.cs

```csharp
// Program.cs
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.IdentityModel.Tokens;

builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(options =>
    {
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidateAudience = true,
            ValidateLifetime = true,
            ValidateIssuerSigningKey = true,
            ValidIssuer = builder.Configuration["Jwt:Issuer"],
            ValidAudience = builder.Configuration["Jwt:Audience"],
            IssuerSigningKey = new SymmetricSecurityKey(
                Encoding.UTF8.GetBytes(
                    builder.Configuration["Jwt:Secret"]!))
        };
    });

builder.Services.AddAuthorization();
```

---

## Middleware d'authentification

```csharp
// Program.cs - L'ordre est important !
var app = builder.Build();

app.UseHttpsRedirection();
app.UseCors("AllowBlazor");

app.UseAuthentication();    // 1. Qui etes-vous ?
app.UseAuthorization();     // 2. Que pouvez-vous faire ?

app.MapControllers();
app.Run();
```

**L'ordre des middlewares est crucial !** `UseAuthentication` doit etre avant `UseAuthorization`.

---

## Controleur d'authentification

```csharp
[ApiController]
[Route("api/[controller]")]
public class AuthController : ControllerBase
{
    private readonly AppDbContext _context;
    private readonly ITokenService _tokenService;

    public AuthController(AppDbContext context, ITokenService tokenService)
    {
        _context = context;
        _tokenService = tokenService;
    }

    [HttpPost("login")]
    public async Task<ActionResult<LoginResponse>> Login(
        LoginRequest request)
    {
        var user = await _context.Utilisateurs
            .FirstOrDefaultAsync(u => u.Email == request.Email);

        if (user == null || !BCrypt.Net.BCrypt.Verify(
            request.MotDePasse, user.MotDePasseHash))
            return Unauthorized("Email ou mot de passe incorrect");

        var token = _tokenService.GenererToken(user);
        return Ok(new LoginResponse { Token = token, Nom = user.Nom });
    }
}
```

---

## Endpoint Register

```csharp
[HttpPost("register")]
public async Task<ActionResult> Register(RegisterRequest request)
{
    // Verifier si l'email existe deja
    if (await _context.Utilisateurs.AnyAsync(
        u => u.Email == request.Email))
        return BadRequest("Cet email est deja utilise");

    var utilisateur = new Utilisateur
    {
        Nom = request.Nom,
        Email = request.Email,
        MotDePasseHash = BCrypt.Net.BCrypt.HashPassword(
            request.MotDePasse),
        Role = "Utilisateur"
    };

    _context.Utilisateurs.Add(utilisateur);
    await _context.SaveChangesAsync();

    return Ok(new { Message = "Inscription reussie" });
}
```

---

## [Authorize] et [AllowAnonymous]

```csharp
[ApiController]
[Route("api/[controller]")]
[Authorize]                        // Toutes les actions protegees
public class TachesController : ControllerBase
{
    [HttpGet]
    public async Task<ActionResult> GetAll() { ... }  // Protege

    [HttpGet("publiques")]
    [AllowAnonymous]               // Exception : accessible sans token
    public async Task<ActionResult> GetPubliques() { ... }

    [HttpDelete("{id}")]
    [Authorize(Roles = "Admin")]   // Seulement les admins
    public async Task<ActionResult> Delete(int id) { ... }
}
```

---

## Acceder aux infos de l'utilisateur connecte

```csharp
[Authorize]
[HttpGet("profil")]
public ActionResult GetProfil()
{
    // Les claims sont disponibles via HttpContext
    var userId = User.FindFirstValue(ClaimTypes.NameIdentifier);
    var nom = User.FindFirstValue(ClaimTypes.Name);
    var email = User.FindFirstValue(ClaimTypes.Email);
    var role = User.FindFirstValue(ClaimTypes.Role);

    return Ok(new
    {
        Id = userId,
        Nom = nom,
        Email = email,
        Role = role
    });
}
```

---

## Page Login dans Blazor

```razor
@page "/login"
@inject HttpClient Http
@inject NavigationManager Navigation

<h3>Connexion</h3>

<EditForm Model="loginModel" OnValidSubmit="SeConnecter">
    <DataAnnotationsValidator />

    <div class="mb-3">
        <label>Email</label>
        <InputText @bind-Value="loginModel.Email" class="form-control" />
        <ValidationMessage For="@(() => loginModel.Email)" />
    </div>

    <div class="mb-3">
        <label>Mot de passe</label>
        <InputText @bind-Value="loginModel.MotDePasse"
                   type="password" class="form-control" />
    </div>

    <button type="submit" class="btn btn-primary">Se connecter</button>

    @if (!string.IsNullOrEmpty(erreur))
    {
        <div class="alert alert-danger mt-3">@erreur</div>
    }
</EditForm>
```

---

## Page Login : Code-behind

```csharp
@code {
    private LoginRequest loginModel = new();
    private string? erreur;

    private async Task SeConnecter()
    {
        try
        {
            var response = await Http.PostAsJsonAsync(
                "api/auth/login", loginModel);

            if (response.IsSuccessStatusCode)
            {
                var result = await response.Content
                    .ReadFromJsonAsync<LoginResponse>();

                // Stocker le token
                await StockerToken(result!.Token);

                Navigation.NavigateTo("/taches");
            }
            else
            {
                erreur = "Email ou mot de passe incorrect";
            }
        }
        catch
        {
            erreur = "Erreur de connexion au serveur";
        }
    }
}
```

---

## Page Register dans Blazor

```razor
@page "/register"
@inject HttpClient Http
@inject NavigationManager Navigation

<h3>Inscription</h3>

<EditForm Model="registerModel" OnValidSubmit="Inscrire">
    <DataAnnotationsValidator />

    <div class="mb-3">
        <label>Nom</label>
        <InputText @bind-Value="registerModel.Nom" class="form-control" />
        <ValidationMessage For="@(() => registerModel.Nom)" />
    </div>

    <div class="mb-3">
        <label>Email</label>
        <InputText @bind-Value="registerModel.Email" class="form-control" />
    </div>

    <div class="mb-3">
        <label>Mot de passe</label>
        <InputText @bind-Value="registerModel.MotDePasse"
                   type="password" class="form-control" />
    </div>

    <button type="submit" class="btn btn-success">S'inscrire</button>
</EditForm>
```

---

## Stockage du token (Blazor Server)

```csharp
// Pour Blazor Server, utiliser ProtectedSessionStorage
@inject ProtectedSessionStorage SessionStorage

@code {
    private async Task StockerToken(string token)
    {
        await SessionStorage.SetAsync("authToken", token);
    }

    private async Task<string?> ObtenirToken()
    {
        var result = await SessionStorage.GetAsync<string>("authToken");
        return result.Success ? result.Value : null;
    }

    private async Task Deconnecter()
    {
        await SessionStorage.DeleteAsync("authToken");
    }
}
```

Pour Blazor WASM, on utilise `localStorage` via JS Interop.

---

## AuthenticationStateProvider personnalise

```csharp
// Auth/CustomAuthStateProvider.cs
public class CustomAuthStateProvider : AuthenticationStateProvider
{
    private readonly ProtectedSessionStorage _storage;

    public CustomAuthStateProvider(ProtectedSessionStorage storage)
    {
        _storage = storage;
    }

    public override async Task<AuthenticationState> GetAuthenticationStateAsync()
    {
        try
        {
            var tokenResult = await _storage.GetAsync<string>("authToken");
            if (!tokenResult.Success || string.IsNullOrEmpty(tokenResult.Value))
                return new AuthenticationState(
                    new ClaimsPrincipal(new ClaimsIdentity()));

            var claims = ParseClaimsFromJwt(tokenResult.Value);
            var identity = new ClaimsIdentity(claims, "jwt");
            return new AuthenticationState(
                new ClaimsPrincipal(identity));
        }
        catch
        {
            return new AuthenticationState(
                new ClaimsPrincipal(new ClaimsIdentity()));
        }
    }
}
```

---

## Parser les claims du JWT

```csharp
// Dans CustomAuthStateProvider
private IEnumerable<Claim> ParseClaimsFromJwt(string jwt)
{
    var payload = jwt.Split('.')[1];

    // Ajuster le padding Base64
    switch (payload.Length % 4)
    {
        case 2: payload += "=="; break;
        case 3: payload += "="; break;
    }

    var bytes = Convert.FromBase64String(payload);
    var json = Encoding.UTF8.GetString(bytes);
    var kvp = JsonSerializer.Deserialize<Dictionary<string, object>>(json)!;

    return kvp.Select(kv => new Claim(kv.Key, kv.Value.ToString()!));
}

// Notifier le changement d'etat
public void NotifierAuthentification()
{
    NotifyAuthenticationStateChanged(GetAuthenticationStateAsync());
}
```

---

## Enregistrement dans Program.cs (Blazor)

```csharp
// Program.cs
builder.Services.AddAuthorizationCore();
builder.Services.AddScoped<AuthenticationStateProvider,
    CustomAuthStateProvider>();

// Ajouter le token aux requetes HTTP
builder.Services.AddScoped<AuthTokenHandler>();
builder.Services.AddHttpClient("API", client =>
{
    client.BaseAddress = new Uri("https://localhost:5001");
}).AddHttpMessageHandler<AuthTokenHandler>();
```

```csharp
// Auth/AuthTokenHandler.cs
public class AuthTokenHandler : DelegatingHandler
{
    protected override async Task<HttpResponseMessage> SendAsync(
        HttpRequestMessage request, CancellationToken ct)
    {
        var token = /* obtenir le token */;
        if (!string.IsNullOrEmpty(token))
            request.Headers.Authorization =
                new AuthenticationHeaderValue("Bearer", token);

        return await base.SendAsync(request, ct);
    }
}
```

---

## CascadingAuthenticationState

```razor
@* App.razor *@
<CascadingAuthenticationState>
    <Router AppAssembly="@typeof(App).Assembly">
        <Found Context="routeData">
            <AuthorizeRouteView RouteData="routeData"
                                DefaultLayout="@typeof(MainLayout)">
                <NotAuthorized>
                    <p>Vous n'etes pas autorise a voir cette page.</p>
                    <a href="/login">Se connecter</a>
                </NotAuthorized>
            </AuthorizeRouteView>
        </Found>
    </Router>
</CascadingAuthenticationState>
```

---

## Protection des routes Blazor

```razor
@* Page protegee *@
@page "/taches"
@attribute [Authorize]

<h3>Mes Taches</h3>
@* Contenu visible uniquement si authentifie *@

@* Page avec role specifique *@
@page "/admin"
@attribute [Authorize(Roles = "Admin")]

<h3>Administration</h3>
```

```razor
@* Affichage conditionnel dans un composant *@
<AuthorizeView>
    <Authorized>
        <p>Bienvenue, @context.User.Identity?.Name !</p>
        <button @onclick="Deconnecter">Se deconnecter</button>
    </Authorized>
    <NotAuthorized>
        <a href="/login">Se connecter</a>
    </NotAuthorized>
</AuthorizeView>
```

---

## AuthorizeView avec Roles

```razor
<AuthorizeView Roles="Admin">
    <Authorized>
        <button class="btn btn-danger"
                @onclick="SupprimerTout">
            Supprimer toutes les taches
        </button>
    </Authorized>
</AuthorizeView>

<AuthorizeView>
    <Authorized>
        <p>Role : @context.User.FindFirst(ClaimTypes.Role)?.Value</p>
    </Authorized>
</AuthorizeView>
```

---

## Bonnes pratiques de securite

1. **Mots de passe** : toujours hasher avec BCrypt ou Argon2
2. **Cle JWT** : minimum 256 bits, stockee en variable d'environnement
3. **HTTPS** : obligatoire en production
4. **Expiration** : tokens courte duree (1-24h)
5. **Refresh tokens** : pour renouveler sans re-login
6. **Validation** : toujours cote serveur, jamais seulement cote client
7. **CORS** : restreindre aux origines connues
8. **Rate limiting** : limiter les tentatives de login

---

## Hashage des mots de passe

```csharp
// Installation : dotnet add package BCrypt.Net-Next

// Hashage (inscription)
var hash = BCrypt.Net.BCrypt.HashPassword("MonMotDePasse");
// Resultat : "$2a$11$..."

// Verification (connexion)
bool valide = BCrypt.Net.BCrypt.Verify(
    "MonMotDePasse", hash);  // true

// JAMAIS faire ceci :
// var hash = SHA256.HashData(motDePasse);  // Pas assez securise
// var hash = MD5.HashData(motDePasse);     // Dangereusement faible
```

BCrypt inclut automatiquement un **salt** et un **cout** ajustable.

---

## Flux complet d'authentification

```
1. Inscription
   Client ──POST /api/auth/register──> Serveur
                                        Hash du mot de passe
                                        Sauvegarde en DB

2. Connexion
   Client ──POST /api/auth/login──> Serveur
                                     Verifie le hash
                                     Genere JWT
          <──── { token: "eyJ..." } ────

3. Requetes authentifiees
   Client ──GET /api/taches──> Serveur
   Header: Authorization:      Verifie le JWT
   Bearer eyJ...               Extrait les claims
          <──── [taches] ────  Retourne les donnees

4. Deconnexion
   Client : supprime le token localement
```

---

## Exercice pratique

1. Installer le package BCrypt.Net-Next
2. Creer le modele `Utilisateur` et les DTOs
3. Implementer `TokenService` pour generer des JWT
4. Creer `AuthController` avec login et register
5. Configurer JWT dans `Program.cs`
6. Creer les pages Login et Register dans Blazor
7. Implementer `CustomAuthStateProvider`
8. Proteger les pages avec `[Authorize]`

**Bonus :** Ajouter un systeme de roles (Admin / Utilisateur).

---

## Resume du Module 9

- L'**authentification** verifie l'identite, l'**autorisation** verifie les droits
- **JWT** est un token autosuffisant (Header + Payload + Signature)
- Les **claims** transportent les infos utilisateur dans le token
- `[Authorize]` protege les endpoints et les pages
- `AuthenticationStateProvider` gere l'etat dans Blazor
- `<AuthorizeView>` affiche du contenu selon l'authentification
- Toujours **hasher** les mots de passe et utiliser **HTTPS**
