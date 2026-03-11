import { Match } from '../lib/types';

interface MatchCardProps {
  match: Match;
}

const MatchCard: React.FC<MatchCardProps> = ({ match }) => {
  return (
    <div className="bg-white p-4 rounded shadow">
      <h3 className="text-lg font-bold">Match ID: {match.id}</h3>
      <p className="text-gray-600">Tournament: {match.tournament_id}</p>
      <p className="text-gray-600">Players: {match.players.join(', ')}</p>
    </div>
  );
};

export default MatchCard;