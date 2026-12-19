# edwc.py
# --------
# MAI 5100 HW2, Part B: managing the East Demerara Water Conservancy as an MDP.
#
#   python edwc.py                 solve with value iteration and print the policy
#   python edwc.py --discount 0.5  try a different discount
#   python edwc.py --learn 5000    also train your Q-learning agent for 5000 episodes
#   python edwc.py --simulate      compare policies over simulated rainy seasons

import argparse
import random

import mdp
import util

BREACH = 'BREACH'
SEASONS = ('dry', 'wet')
ACTIONS = ('hold', 'sluice', 'relief')

DEFAULT_PARAMS = {
    'maxLevel': 5,
    # P(units of water flowing in this week), by season
    'inflow': {'dry': {0: 0.6, 1: 0.3, 2: 0.1},
               'wet': {0: 0.2, 1: 0.5, 2: 0.3}},
    # P(season changes this week)
    'switchProb': 0.2,
    # P(units of water released this week), by action
    'drain': {'hold': {0: 1.0},
              'sluice': {1: 0.6, 0: 0.4},
              'relief': {2: 0.8, 3: 0.2}},
    # immediate cost of each action
    'actionReward': {'hold': 0.0, 'sluice': -1.0, 'relief': -6.0},
    # reward for the level the conservancy ends the week at
    'levelReward': {0: -4.0, 1: 0.0, 2: 2.0, 3: 2.0, 4: 0.0, 5: -3.0},
    'breachReward': -100.0,
    'start': ('dry', 2),
}


class EDWCMDP(mdp.MarkovDecisionProcess):
    """
    States are (season, level) pairs, for example ('wet', 3), plus the
    terminal state BREACH. Each week, in this order:

      1. The operator chooses an action. The water released is drawn from
         params['drain'][action], and the level cannot fall below 0.
      2. Rain and runoff flow in. The inflow is drawn from
         params['inflow'][season], using the season at the START of the week.
      3. If the new level is above params['maxLevel'], the dam breaches and
         the next state is BREACH. Otherwise the season for next week stays
         the same with probability 1 - params['switchProb'], and switches
         (dry <-> wet) with probability params['switchProb'].

    The reward for a transition is the action's cost plus either
    params['levelReward'][newLevel], or params['breachReward'] if the
    dam breaches.
    """

    def __init__(self, params=None):
        self.params = dict(DEFAULT_PARAMS)
        if params:
            self.params.update(params)
        self.maxLevel = self.params['maxLevel']

    def getStates(self):
        return [(s, l) for s in SEASONS for l in range(self.maxLevel + 1)] + [BREACH]

    def getStartState(self):
        return self.params['start']

    def getPossibleActions(self, state):
        if self.isTerminal(state):
            return ()
        return ACTIONS

    def isTerminal(self, state):
        return state == BREACH

    def otherSeason(self, season):
        return 'wet' if season == 'dry' else 'dry'

    def getTransitionStatesAndProbs(self, state, action):
        """
        Return a list of (nextState, probability) pairs. Each next state
        should appear only once, and the probabilities should sum to 1.
        Leave out next states with probability 0.
        """
        "*** YOUR CODE HERE ***"
        util.raiseNotDefined()

    def getReward(self, state, action, nextState):
        "*** YOUR CODE HERE ***"
        util.raiseNotDefined()


class EDWCEnvironment:
    """Samples weeks from an EDWCMDP, for the learning agents."""

    def __init__(self, edwc, rng=None):
        self.mdp = edwc
        self.rng = rng or random.Random()
        self.reset()

    def reset(self):
        self.state = self.mdp.getStartState()

    def getCurrentState(self):
        return self.state

    def getPossibleActions(self, state):
        return self.mdp.getPossibleActions(state)

    def doAction(self, action):
        r = self.rng.random()
        total = 0.0
        successors = self.mdp.getTransitionStatesAndProbs(self.state, action)
        for nextState, prob in successors:
            total += prob
            if r < total:
                break
        reward = self.mdp.getReward(self.state, action, nextState)
        self.state = nextState
        return nextState, reward


def policyTable(edwc, policyFn, valueFn=None):
    lines = ['level | ' + ' | '.join('%-14s' % s for s in SEASONS)]
    for l in range(edwc.maxLevel, -1, -1):
        cells = []
        for s in SEASONS:
            cell = str(policyFn((s, l)))
            if valueFn:
                cell += ' (%.1f)' % valueFn((s, l))
            cells.append('%-14s' % cell)
        lines.append('%5d | ' % l + ' | '.join(cells))
    return '\n'.join(lines)


def runSeason(edwc, policyFn, weeks, rng):
    env = EDWCEnvironment(edwc, rng)
    total = 0.0
    for _ in range(weeks):
        state = env.getCurrentState()
        if edwc.isTerminal(state):
            return total, True
        _, reward = env.doAction(policyFn(state))
        total += reward
    return total, edwc.isTerminal(env.getCurrentState())


def simulate(edwc, policies, seasons=2000, weeks=26, seed=0):
    print('\n%d simulated seasons of %d weeks, starting at %s' % (seasons, weeks, edwc.getStartState()))
    print('%-22s %12s %12s' % ('policy', 'avg reward', 'breach rate'))
    for name, fn in policies.items():
        rng = random.Random(seed)
        results = [runSeason(edwc, fn, weeks, rng) for _ in range(seasons)]
        avg = sum(r for r, _ in results) / seasons
        breach = sum(b for _, b in results) / seasons
        print('%-22s %12.2f %11.1f%%' % (name, avg, 100 * breach))


def trainQLearning(edwc, episodes, discount, epsilon=0.3, alpha=0.1, weeks=52, seed=0):
    import qlearningAgents
    random.seed(seed)
    env = EDWCEnvironment(edwc, random.Random(seed))
    agent = qlearningAgents.QLearningAgent(actionFn=edwc.getPossibleActions,
                                           gamma=discount, alpha=alpha, epsilon=epsilon,
                                           numTraining=episodes)
    for _ in range(episodes):
        env.reset()
        agent.startEpisode()
        for _ in range(weeks):
            state = env.getCurrentState()
            if edwc.isTerminal(state):
                break
            action = agent.getAction(state)
            nextState, reward = env.doAction(action)
            agent.observeTransition(state, action, nextState, reward)
        agent.stopEpisode()
    agent.epsilon = 0.0
    return agent


def thresholdPolicy(state):
    """A simple rule of thumb: release water when the level gets high."""
    season, level = state
    if level >= 4:
        return 'relief'
    if level >= 3:
        return 'sluice'
    return 'hold'


if __name__ == '__main__':
    import valueIterationAgents
    parser = argparse.ArgumentParser()
    parser.add_argument('--discount', type=float, default=0.9)
    parser.add_argument('--iterations', type=int, default=200)
    parser.add_argument('--learn', type=int, default=0, metavar='EPISODES')
    parser.add_argument('--simulate', action='store_true')
    parser.add_argument('--seasons', type=int, default=2000)
    args = parser.parse_args()

    edwc = EDWCMDP()
    vi = valueIterationAgents.ValueIterationAgent(edwc, discount=args.discount, iterations=args.iterations)
    print('Value iteration (discount %.2f, %d iterations): policy (value)' % (args.discount, args.iterations))
    print(policyTable(edwc, vi.getPolicy, vi.getValue))

    policies = {'value iteration': vi.getPolicy,
                'threshold rule': thresholdPolicy,
                'always hold': lambda s: 'hold',
                'always relief': lambda s: 'relief'}
    if args.learn:
        agent = trainQLearning(edwc, args.learn, args.discount)
        print('\nQ-learning after %d episodes: greedy policy (value)' % args.learn)
        print(policyTable(edwc, agent.getPolicy, agent.getValue))
        agree = sum(agent.getPolicy(s) == vi.getPolicy(s) for s in edwc.getStates() if not edwc.isTerminal(s))
        print('Agrees with value iteration in %d of %d states' % (agree, len(edwc.getStates()) - 1))
        policies['Q-learning'] = agent.getPolicy
    if args.simulate:
        simulate(edwc, policies, seasons=args.seasons)
