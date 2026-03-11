import { Tournament } from '../lib/types';

interface TournamentCardProps {
  tournament: Tournament;
}

const TournamentCard: React.FC<TournamentCardProps> = ({ tournament }) => {
  return (
    <div className="bg-white p-4 rounded shadow">
      <h3 className="text-lg font-bold">{tournament.name}</h3>
      <p className="text-gray-600">Date: {tournament.date}</p>
      <p className="text-gray-600">Location: {tournament.location}</p>
    </div>
  );
};

export default TournamentCard;