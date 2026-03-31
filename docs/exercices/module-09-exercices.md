# Module 9 : Authentification - Exercices

## Preparation

```bash
git checkout starter/module-09
git checkout -b travail/module-09
```

## Exercice 1 : Configuration JWT

**Objectif** : Configurer l'authentification JWT dans l'API.

### Etape 1 : Ajouter les packages

```bash
dotnet add src/TaskFlow.API package Microsoft.AspNetCore.Authentication.JwtBearer
```

### Etape 2 : Ajouter dans appsettings.json

```json
"Jwt": {
  "Key": "TaskFlowPro-SuperSecret-Key-Min32Chars!!",
  "Issuer": "TaskFlow.API",
  "Audience": "TaskFlow.Web",
  "ExpireMinutes": 60
}
```

### Etape 3 : Configurer dans Program.cs

```csharp
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.IdentityModel.Tokens;
using System.Text;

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
                Encoding.UTF8.GetBytes(builder.Configuration["Jwt:Key"]!))
        };
    });

// Ajouter apres app creation
app.UseAuthentication();
app.UseAuthorization();
```

**Resultat** : JWT configure dans le pipeline.

## Exercice 2 : AuthService et AuthController

**Objectif** : Creer le service de generation de tokens et le controller.

### Etape 1 : Creer Services/AuthService.cs

```csharp
using Microsoft.IdentityModel.Tokens;
using System.IdentityModel.Tokens.Jwt;
using System.Security.Claims;
using System.Text;

namespace TaskFlow.API.Services;

public class AuthService
{
    private readonly IConfiguration _config;
    private static readonly Dictionary<string, string> _users = new();

    public AuthService(IConfiguration config) => _config = config;

    public bool Inscrire(string email, string motDePasse)
    {
        if (_users.ContainsKey(email)) return false;
        _users[email] = motDePasse;
        return true;
    }

    public string? Connecter(string email, string motDePasse)
    {
        if (!_users.TryGetValue(email, out var mdp) || mdp != motDePasse) return null;
        return GenererToken(email);
    }

    private string GenererToken(string email)
    {
        var key = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(_config["Jwt:Key"]!));
        var claims = new[] { new Claim(ClaimTypes.Email, email) };
        var token = new JwtSecurityToken(
            issuer: _config["Jwt:Issuer"],
            audience: _config["Jwt:Audience"],
            claims: claims,
            expires: DateTime.Now.AddMinutes(double.Parse(_config["Jwt:ExpireMinutes"]!)),
            signingCredentials: new SigningCredentials(key, SecurityAlgorithms.HmacSha256));
        return new JwtSecurityTokenHandler().WriteToken(token);
    }
}
```

### Etape 2 : Creer Controllers/AuthController.cs

```csharp
using Microsoft.AspNetCore.Mvc;
using TaskFlow.API.Services;

namespace TaskFlow.API.Controllers;

[ApiController]
[Route("api/[controller]")]
public class AuthController : ControllerBase
{
    private readonly AuthService _auth;
    public AuthController(AuthService auth) => _auth = auth;

    public record LoginDto(string Email, string MotDePasse);
    public record TokenDto(string Token);

    [HttpPost("inscription")]
    public IActionResult Inscrire(LoginDto dto) =>
        _auth.Inscrire(dto.Email, dto.MotDePasse) ? Ok("Compte cree") : Conflict("Email deja utilise");

    [HttpPost("connexion")]
    public IActionResult Connecter(LoginDto dto)
    {
        var token = _auth.Connecter(dto.Email, dto.MotDePasse);
        return token is null ? Unauthorized("Identifiants invalides") : Ok(new TokenDto(token));
    }
}
```

### Etape 3 : Enregistrer dans Program.cs

```csharp
builder.Services.AddSingleton<AuthService>();
```

**Resultat** : Endpoints /api/auth/inscription et /api/auth/connexion fonctionnels.

## Exercice 3 : Proteger les endpoints

**Objectif** : Ajouter [Authorize] sur le controller des taches.

### Etape 1 : Modifier TachesController.cs

```csharp
using Microsoft.AspNetCore.Authorization;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class TachesController : ControllerBase
```

**Resultat** : Les endpoints taches retournent 401 sans token.

## Exercice 4 : Pages Blazor Connexion/Inscription

**Objectif** : Creer les pages d'authentification.

### Etape 1 : Creer Components/Pages/Connexion.razor

```razor
@page "/connexion"
@rendermode InteractiveServer
@inject HttpClient Http
@inject NavigationManager Navigation

<h2>Connexion</h2>

<div class="col-md-4">
    <div class="mb-3">
        <label class="form-label">Email</label>
        <input @bind="email" type="email" class="form-control" />
    </div>
    <div class="mb-3">
        <label class="form-label">Mot de passe</label>
        <input @bind="motDePasse" type="password" class="form-control" />
    </div>
    <button @onclick="SeConnecter" class="btn btn-primary">Se connecter</button>
    <a href="/inscription" class="btn btn-link">Creer un compte</a>
    @if (!string.IsNullOrEmpty(erreur))
    {
        <div class="alert alert-danger mt-2">@erreur</div>
    }
</div>

@code {
    private string email = "", motDePasse = "", erreur = "";

    private async Task SeConnecter()
    {
        var response = await Http.PostAsJsonAsync("api/auth/connexion", new { email, motDePasse });
        if (response.IsSuccessStatusCode) Navigation.NavigateTo("/taches");
        else erreur = "Identifiants invalides";
    }
}
```

**Resultat** : Pages de connexion et inscription fonctionnelles.

## Verification finale

```bash
git add .
git diff module/09-authentification
```
