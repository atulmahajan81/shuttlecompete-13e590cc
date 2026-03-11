export interface Tournament {
  id: string;
  name: string;
  date: string;
  location: string;
}

export interface Match {
  id: string;
  tournament_id: string;
  players: string[];
}