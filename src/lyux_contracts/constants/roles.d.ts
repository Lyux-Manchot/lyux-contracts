// Types TypeScript des rôles et permissions LyuX.
// Miroir de src/lyux_contracts/constants/roles.py

export type RoleId = 'admin' | 'technicien' | 'direction' | 'viesco' | 'enseignant' | 'eleve';

export type RoleTone = 'violet' | 'brand' | 'warning' | 'success' | 'neutral';

export type PermissionKey =
  | 'dashboard.view'
  | 'parc.view'
  | 'parc.manage'
  | 'parc.room_lock'
  | 'parc.ssh_exec'
  | 'apps.view'
  | 'apps.manage'
  | 'profiles.view'
  | 'profiles.manage'
  | 'releases.view'
  | 'releases.manage'
  | 'users.view'
  | 'users.manage'
  | 'roles.view'
  | 'roles.manage'
  | 'setup.manage'
  | 'cockpit.access'
  | 'sessions.multi';

export interface Role {
  id: RoleId | (string & {});
  name: string;
  description: string;
  priority: number;
  system: boolean;
}

export interface PermissionRow {
  key: PermissionKey | (string & {});
  feature: string;
  admin: boolean;
  technicien: boolean;
  direction: boolean;
  viesco: boolean;
  enseignant: boolean;
  eleve: boolean;
}

export type RoleLabels = Record<RoleId, string>;
export type RoleTones = Record<RoleId, RoleTone>;
