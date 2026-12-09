// Types TypeScript du manifeste de profil LyuX.
// Miroir de src/lyux_contracts/schemas/profile_manifest.py
// — une modification dans un des deux fichiers doit être répliquée dans l'autre.

export type ApplyState =
  | 'pending'
  | 'verifying'
  | 'downloading'
  | 'applying'
  | 'applied'
  | 'failed'
  | 'rolling_back';

export type ArtifactType =
  | 'deb'
  | 'apt-repository'
  | 'flatpak'
  | 'theme'
  | 'kde-config'
  | 'kiosk-config'
  | 'veyon-config'
  | 'ansible-playbook-signed'
  | 'lyux-asset'
  | 'config'
  | 'ansible';

export type StableProfile =
  | 'standard'
  | 'nsi'
  | 'sciences'
  | 'multimedia'
  | 'atelier'
  | 'prof'
  | 'eleve';

export interface ManifestScope {
  role: string;
  scope_id: string;
}

export interface ManifestArtifact {
  type: ArtifactType;
  name: string;
  version?: string;
  url?: string;
  sha256?: string;
  content?: Record<string, unknown>;
}

export interface ProfileManifest {
  schema: 'lyux-profile-manifest';
  schema_version: 1;
  scope: ManifestScope;
  profile: StableProfile;
  artifacts: ManifestArtifact[];
  signature: string;
  key_id?: string;
  issued_at?: string;
}
